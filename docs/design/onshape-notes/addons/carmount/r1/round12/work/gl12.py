#!/usr/bin/env python3
"""page12/new: small offline renderer (EGL + PyOpenGL) that mimics the page11 three.js look (no web, no Chrome).
Kinds/colours follow page11/work/viewer.js. Labels, title and the CONCEPT tag are drawn with PIL afterwards.
render(items, cam, out, title, labels=[(text, xyz)], notes=..., clip=(n, c), lines=[...], ortho=None)"""
import os, sys, math
os.environ.setdefault('PYOPENGL_PLATFORM', 'egl')
sys.path.append('/usr/lib/python3/dist-packages')
import numpy as np
from OpenGL import EGL
from OpenGL import GL as gl
import ctypes
from PIL import Image, ImageDraw, ImageFont

COL = dict(chair=0xeee8dc, car=0x9ea3a8, seat=0x80858c, part=0xe8772e, screw=0x7d858f, mark=0xd8232a, steel=0x464e58,
           alu=0xd3d9e0, mod=0x8e3fd6, rubber=0x2b2c2e, tape=0x6fb7e8, ghost=0xeee8dc, ghostp=0xe8772e, ghostm=0x8e3fd6,
           cushion=0x6f8fb0, capp=0xc4561a, capc=0xcfc8b8, bush=0xf7c99a, red=0xd8232a, white=0xffffff, dark=0x3a3a3a)
GHOST = {'ghost': 0.28, 'ghostp': 0.30, 'ghostm': 0.30, 'cushion': 0.38}
BG = (0xf3 / 255, 0xf2 / 255, 0xef / 255)
FONT = '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
FONTB = '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
FONTSB = '/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf'
if not os.path.exists(FONTSB): FONTSB = FONTB

_CTX = None


def _ctx():
    global _CTX
    if _CTX: return _CTX
    dpy = EGL.eglGetDisplay(EGL.EGL_DEFAULT_DISPLAY)
    EGL.eglInitialize(dpy, None, None)
    attrs = [EGL.EGL_SURFACE_TYPE, EGL.EGL_PBUFFER_BIT, EGL.EGL_RED_SIZE, 8, EGL.EGL_GREEN_SIZE, 8, EGL.EGL_BLUE_SIZE, 8,
             EGL.EGL_DEPTH_SIZE, 24, EGL.EGL_RENDERABLE_TYPE, EGL.EGL_OPENGL_BIT, EGL.EGL_NONE]
    cfg = EGL.EGLConfig(); n = EGL.EGLint()
    EGL.eglChooseConfig(dpy, (EGL.EGLint * len(attrs))(*attrs), ctypes.pointer(cfg), 1, ctypes.pointer(n))
    surf = EGL.eglCreatePbufferSurface(dpy, cfg, (EGL.EGLint * 5)(EGL.EGL_WIDTH, 16, EGL.EGL_HEIGHT, 16, EGL.EGL_NONE))
    EGL.eglBindAPI(EGL.EGL_OPENGL_API)
    ctx = EGL.eglCreateContext(dpy, cfg, EGL.EGL_NO_CONTEXT, None)
    EGL.eglMakeCurrent(dpy, surf, surf, ctx)
    _CTX = (dpy, surf, ctx); return _CTX


VS = """#version 330
layout(location=0) in vec3 p; layout(location=1) in vec3 n;
uniform mat4 MVP; out vec3 vn; out vec3 vp;
void main(){ vn=n; vp=p; gl_Position=MVP*vec4(p,1.0); }"""
FS = """#version 330
in vec3 vn; in vec3 vp; uniform vec3 col; uniform float alpha; uniform vec4 clip; uniform int useClip; uniform vec3 eye;
uniform float rough; uniform float metal; out vec4 o;
vec3 aces(vec3 x){ return clamp((x*(2.51*x+0.03))/(x*(2.43*x+0.59)+0.14),0.0,1.0); }
void main(){
  if(useClip==1 && dot(clip.xyz,vp)+clip.w<0.0) discard;
  vec3 c = pow(col, vec3(2.2));
  if(!gl_FrontFacing && useClip==1){ o=vec4(pow(c*0.42*1.6,vec3(1.0/2.2)),1.0); return; }
  vec3 N = normalize(vn); if(!gl_FrontFacing) N=-N;
  vec3 V = normalize(eye-vp);
  float hemi = 0.5+0.5*N.z;
  vec3 amb = mix(pow(vec3(0x8a,0x84,0x78)/255.0,vec3(2.2)), vec3(1.0), hemi)*1.25;
  vec3 L1 = normalize(vec3(-600,900,1400)); vec3 L2 = normalize(vec3(900,-500,600)); vec3 L3=normalize(vec3(200,-1200,300));
  vec3 d = amb*0.30 + 2.1*max(dot(N,L1),0.0)*vec3(1.0)*0.38 + 0.7*max(dot(N,L2),0.0)*vec3(0.87,0.91,1.0)*0.38 + 0.5*max(dot(N,L3),0.0)*0.38;
  vec3 H = normalize(L1+V); float sp = pow(max(dot(N,H),0.0), mix(80.0,8.0,rough))*(1.0-rough)*0.6;
  vec3 lit = c*d*(1.0-0.5*metal) + vec3(sp)*mix(vec3(0.04),c,metal)*4.0;
  lit = aces(lit*1.05*1.3);
  o = vec4(pow(lit, vec3(1.0/2.2)), alpha);
}"""
LVS = """#version 330
layout(location=0) in vec3 p; uniform mat4 MVP; out vec3 vp; void main(){ vp=p; gl_Position=MVP*vec4(p,1.0); }"""
LFS = """#version 330
in vec3 vp; uniform vec3 col; uniform float alpha; uniform vec4 clip; uniform int useClip; out vec4 o;
void main(){ if(useClip==1 && dot(clip.xyz,vp)+clip.w<0.0) discard; o=vec4(col,alpha); }"""
ROUGH = dict(chair=0.62, car=0.9, seat=0.85, part=0.42, screw=0.32, steel=0.5, alu=0.32, mark=0.4, mod=0.5, rubber=0.95, tape=0.6)


def _prog(vs, fs):
    def sh(src, t):
        s = gl.glCreateShader(t); gl.glShaderSource(s, src); gl.glCompileShader(s)
        if not gl.glGetShaderiv(s, gl.GL_COMPILE_STATUS): raise RuntimeError(gl.glGetShaderInfoLog(s))
        return s
    p = gl.glCreateProgram(); gl.glAttachShader(p, sh(vs, gl.GL_VERTEX_SHADER)); gl.glAttachShader(p, sh(fs, gl.GL_FRAGMENT_SHADER))
    gl.glLinkProgram(p); return p


def look(eye, tgt, up=(0, 0, 1)):
    f = np.asarray(tgt, float) - eye; f /= np.linalg.norm(f)
    u = np.asarray(up, float)
    if abs(np.dot(f, u)) > 0.999: u = np.array([0, 1.0, 0])
    s = np.cross(f, u); s /= np.linalg.norm(s); u = np.cross(s, f)
    M = np.eye(4); M[0, :3], M[1, :3], M[2, :3] = s, u, -f; M[:3, 3] = -M[:3, :3] @ eye
    return M


def persp(fov, asp, n, f):
    t = 1 / math.tan(math.radians(fov) / 2)
    return np.array([[t / asp, 0, 0, 0], [0, t, 0, 0], [0, 0, (f + n) / (n - f), 2 * f * n / (n - f)], [0, 0, -1, 0]])


def orthom(h, asp, n, f):
    w = h * asp
    return np.array([[1 / w, 0, 0, 0], [0, 1 / h, 0, 0], [0, 0, -2 / (f - n), -(f + n) / (f - n)], [0, 0, 0, 1]])


class Cam:
    def __init__(self, dirv, tgt, dist, ortho=None, W=1400, H=860, up=(0, 0, 1)):
        d = np.asarray(dirv, float); d /= np.linalg.norm(d)
        self.tgt = np.asarray(tgt, float); self.eye = self.tgt + d * dist; self.W, self.H = W, H
        self.V = look(self.eye, self.tgt, up)
        self.P = orthom(ortho / 2, W / H, 5, 20000) if ortho else persp(30, W / H, 5, 20000)
        self.MVP = self.P @ self.V

    def px(self, p):
        q = self.MVP @ np.array([*p, 1.0]); q = q[:3] / q[3]
        return ((q[0] + 1) / 2 * self.W, (1 - q[1]) / 2 * self.H)


def _edges(m, ang=28):
    try:
        import trimesh
        sel = m.face_adjacency_angles > math.radians(ang)
        e = m.face_adjacency_edges[sel]
        return np.asarray(m.vertices, np.float32)[e].reshape(-1, 3)
    except Exception:
        return None


def _smooth(m, kind):
    import trimesh
    try:
        s = trimesh.graph.smooth_shade(m, angle=math.radians(38 if kind in ('part', 'mod') else 32))
    except Exception:
        s = m
    return np.asarray(s.vertices, np.float32), np.asarray(s.vertex_normals, np.float32), np.asarray(s.faces, np.uint32)


def render(items, cam, out, title='', labels=(), notes=(), clip=None, lines=(), ss=2, tag=True, edges=True, draw2d=None,
           fs=15, tagtext='CONCEPT SHAPES · car = ESTIMATE', extra_tag=None, galpha=None):
    """items: list of (mesh, kind) or (mesh, kind, clipFlag). lines: list of (pts Nx3, rgb hex, width_px, dashed, alpha)
    labels: (text, xyz) callouts placed in left/right columns like viewer.js; notes: same but orange-brown text."""
    _ctx()
    W, H = cam.W * ss, cam.H * ss
    fbo = gl.glGenFramebuffers(1); gl.glBindFramebuffer(gl.GL_FRAMEBUFFER, fbo)
    rb = gl.glGenRenderbuffers(2)
    gl.glBindRenderbuffer(gl.GL_RENDERBUFFER, rb[0]); gl.glRenderbufferStorage(gl.GL_RENDERBUFFER, gl.GL_RGBA8, W, H)
    gl.glFramebufferRenderbuffer(gl.GL_FRAMEBUFFER, gl.GL_COLOR_ATTACHMENT0, gl.GL_RENDERBUFFER, rb[0])
    gl.glBindRenderbuffer(gl.GL_RENDERBUFFER, rb[1]); gl.glRenderbufferStorage(gl.GL_RENDERBUFFER, gl.GL_DEPTH_COMPONENT24, W, H)
    gl.glFramebufferRenderbuffer(gl.GL_FRAMEBUFFER, gl.GL_DEPTH_ATTACHMENT, gl.GL_RENDERBUFFER, rb[1])
    gl.glViewport(0, 0, W, H)
    gl.glClearColor(*BG, 1); gl.glClear(gl.GL_COLOR_BUFFER_BIT | gl.GL_DEPTH_BUFFER_BIT)
    gl.glEnable(gl.GL_DEPTH_TEST)
    P = _prog(VS, FS); LP = _prog(LVS, LFS)
    MVP = cam.MVP.astype(np.float32)
    vao = gl.glGenVertexArrays(1); gl.glBindVertexArray(vao)

    def draw(V, N, F, kind, a, use_clip):
        gl.glUseProgram(P)
        gl.glUniformMatrix4fv(gl.glGetUniformLocation(P, 'MVP'), 1, gl.GL_TRUE, MVP)
        c = COL.get(kind, 0x888888)
        gl.glUniform3f(gl.glGetUniformLocation(P, 'col'), ((c >> 16) & 255) / 255, ((c >> 8) & 255) / 255, (c & 255) / 255)
        gl.glUniform1f(gl.glGetUniformLocation(P, 'alpha'), a)
        gl.glUniform3f(gl.glGetUniformLocation(P, 'eye'), *cam.eye)
        gl.glUniform1f(gl.glGetUniformLocation(P, 'rough'), ROUGH.get(kind, 0.6))
        gl.glUniform1f(gl.glGetUniformLocation(P, 'metal'), 0.85 if kind == 'screw' else 0.55 if kind == 'steel' else 0.0)
        gl.glUniform1i(gl.glGetUniformLocation(P, 'useClip'), 1 if (use_clip and clip is not None) else 0)
        if clip is not None: gl.glUniform4f(gl.glGetUniformLocation(P, 'clip'), *clip)
        b = gl.glGenBuffers(3)
        gl.glBindBuffer(gl.GL_ARRAY_BUFFER, b[0]); gl.glBufferData(gl.GL_ARRAY_BUFFER, V.nbytes, V, gl.GL_STATIC_DRAW)
        gl.glVertexAttribPointer(0, 3, gl.GL_FLOAT, False, 0, None); gl.glEnableVertexAttribArray(0)
        gl.glBindBuffer(gl.GL_ARRAY_BUFFER, b[1]); gl.glBufferData(gl.GL_ARRAY_BUFFER, N.nbytes, N, gl.GL_STATIC_DRAW)
        gl.glVertexAttribPointer(1, 3, gl.GL_FLOAT, False, 0, None); gl.glEnableVertexAttribArray(1)
        gl.glBindBuffer(gl.GL_ELEMENT_ARRAY_BUFFER, b[2]); gl.glBufferData(gl.GL_ELEMENT_ARRAY_BUFFER, F.nbytes, F, gl.GL_STATIC_DRAW)
        gl.glDrawElements(gl.GL_TRIANGLES, F.size, gl.GL_UNSIGNED_INT, None)
        gl.glDeleteBuffers(3, b)

    def drawlines(pts, c, a, use_clip, width):
        gl.glUseProgram(LP)
        gl.glUniformMatrix4fv(gl.glGetUniformLocation(LP, 'MVP'), 1, gl.GL_TRUE, MVP)
        gl.glUniform3f(gl.glGetUniformLocation(LP, 'col'), ((c >> 16) & 255) / 255, ((c >> 8) & 255) / 255, (c & 255) / 255)
        gl.glUniform1f(gl.glGetUniformLocation(LP, 'alpha'), a)
        gl.glUniform1i(gl.glGetUniformLocation(LP, 'useClip'), 1 if (use_clip and clip is not None) else 0)
        if clip is not None: gl.glUniform4f(gl.glGetUniformLocation(LP, 'clip'), *clip)
        gl.glDisableVertexAttribArray(1)
        b = gl.glGenBuffers(1); pts = np.ascontiguousarray(pts, np.float32)
        gl.glBindBuffer(gl.GL_ARRAY_BUFFER, b); gl.glBufferData(gl.GL_ARRAY_BUFFER, pts.nbytes, pts, gl.GL_STATIC_DRAW)
        gl.glVertexAttribPointer(0, 3, gl.GL_FLOAT, False, 0, None); gl.glEnableVertexAttribArray(0)
        gl.glLineWidth(width)
        gl.glDrawArrays(gl.GL_LINES, 0, len(pts)); gl.glDeleteBuffers(1, [b])

    norm = []
    for it in items:
        m, kind = it[0], it[1]; uc = it[2] if len(it) > 2 else (kind in ('car', 'seat'))
        norm.append((m, kind, uc))
    gl.glEnable(gl.GL_POLYGON_OFFSET_FILL); gl.glPolygonOffset(1.0, 1.0)
    for m, kind, uc in norm:
        if kind in GHOST: continue
        V, N, F = _smooth(m, kind)
        if clip is not None and uc: gl.glDisable(gl.GL_CULL_FACE)
        draw(V, N, F, kind, 1.0, uc)
    gl.glDisable(gl.GL_POLYGON_OFFSET_FILL)
    if edges:
        for m, kind, uc in norm:
            if kind in ('car', 'seat') or kind in GHOST or kind in ('mark', 'red'): continue
            e = _edges(m)
            if e is None or not len(e): continue
            lc = 0x6b2e08 if kind == 'part' else 0x3b0f66 if kind == 'mod' else 0x55524c
            gl.glEnable(gl.GL_BLEND); gl.glBlendFunc(gl.GL_SRC_ALPHA, gl.GL_ONE_MINUS_SRC_ALPHA)
            drawlines(e, lc, 0.35 if kind == 'chair' else 0.55, uc, 1.2 * ss)
    gl.glEnable(gl.GL_BLEND); gl.glBlendFunc(gl.GL_SRC_ALPHA, gl.GL_ONE_MINUS_SRC_ALPHA)
    gl.glDepthMask(gl.GL_FALSE)
    for m, kind, uc in norm:
        if kind not in GHOST: continue
        V, N, F = _smooth(m, kind)
        draw(V, N, F, kind, (galpha if (galpha and kind == 'ghost') else GHOST[kind]), uc)
    gl.glDepthMask(gl.GL_TRUE)
    # 3D lines (depth-tested unless 'top' flag)
    for ln in lines:
        pts, c, wpx, dashed, a = ln[:5]; ontop = ln[5] if len(ln) > 5 else True
        pts = np.asarray(pts, float)
        segs = []
        for i in range(len(pts) - 1):
            p0, p1 = pts[i], pts[i + 1]; L = np.linalg.norm(p1 - p0)
            if dashed:
                k = max(1, int(L / dashed));
                for j in range(0, k, 2): segs += [p0 + (p1 - p0) * j / k, p0 + (p1 - p0) * min(j + 1, k) / k]
            else: segs += [p0, p1]
        if ontop: gl.glDisable(gl.GL_DEPTH_TEST)
        drawlines(np.array(segs), c, a, False, wpx * ss)
        gl.glEnable(gl.GL_DEPTH_TEST)
    gl.glFinish()
    data = gl.glReadPixels(0, 0, W, H, gl.GL_RGBA, gl.GL_UNSIGNED_BYTE)
    im = Image.frombytes('RGBA', (W, H), data).transpose(Image.FLIP_TOP_BOTTOM).convert('RGB')
    im = im.resize((cam.W, cam.H), Image.LANCZOS)
    gl.glDeleteFramebuffers(1, [fbo]); gl.glDeleteRenderbuffers(2, rb); gl.glDeleteProgram(P); gl.glDeleteProgram(LP)
    overlay(im, cam, title, labels, notes, tag, draw2d, fs, tagtext, extra_tag)
    im.save(out, optimize=True)
    print('wrote', out)
    return im


def overlay(im, cam, title, labels, notes, tag, draw2d, fs, tagtext, extra_tag):
    d = ImageDraw.Draw(im)
    if draw2d: draw2d(d, cam)
    w, h = im.size
    f = ImageFont.truetype(FONT, fs); ft = ImageFont.truetype(FONTSB, 18); fg = ImageFont.truetype(FONTB, 11)
    L = []
    for txt, p in labels: L.append(dict(text=txt, a=cam.px(p), note=False))
    for txt, p in notes: L.append(dict(text=txt, a=cam.px(p), note=True))
    colW = min(300, int(w * 0.24))
    def wrap(t):
        words = t.split(); out = []; cur = ''
        for wd in words:
            if d.textlength((cur + ' ' + wd).strip(), font=f) > colW: out.append(cur); cur = wd
            else: cur = (cur + ' ' + wd).strip()
        out.append(cur); return out
    lh = int(fs * 1.35)
    for side in 'lr':
        S = sorted([l for l in L if (l['a'][0] < w / 2) == (side == 'l')], key=lambda l: l['a'][1])
        y = 70
        for l in S:
            l['lines'] = wrap(l['text']); hh = len(l['lines']) * lh
            l['ly'] = max(y, min(l['a'][1] - lh / 2, h - 20 - hh)); y = l['ly'] + hh + 12; l['side'] = side
        bottom = h - 12
        for l in reversed(S):
            hh = len(l['lines']) * lh
            if l['ly'] + hh > bottom: l['ly'] = bottom - hh
            bottom = l['ly'] - 12
    for l in L:
        tw = max(d.textlength(s, font=f) for s in l['lines'])
        for i, s in enumerate(l['lines']):
            sw = d.textlength(s, font=f); yy = l['ly'] + i * lh
            x0 = 14 if l['side'] == 'l' else w - 14 - sw
            d.rounded_rectangle((x0 - 5, yy - 1, x0 + sw + 5, yy + lh - 1), 4, fill=(252, 251, 249), outline=(222, 220, 216))
            d.text((x0, yy), s, font=f, fill=(154, 52, 18) if l['note'] else (29, 29, 27))
        y0 = l['ly'] + lh * 0.5
        lx = 14 + tw + 6 if l['side'] == 'l' else w - 14 - tw - 6
        lx2 = lx + 12 if l['side'] == 'l' else lx - 12
        d.line([(lx, y0), (lx2, y0), l['a']], fill=(43, 42, 40), width=1)
        ax, ay = l['a']; d.ellipse((ax - 3.2, ay - 3.2, ax + 3.2, ay + 3.2), fill=(43, 42, 40))
    # title + tag
    d.text((16, 10), title, font=ft, fill=(29, 29, 27))
    x = 16 + d.textlength(title, font=ft) + 10
    for t, (fg_c, bd, bgc) in ([(tagtext, ((154, 52, 18), (232, 119, 46), (255, 247, 239)))] if tag else []) + \
            ([(extra_tag, ((150, 20, 20), (216, 35, 42), (255, 240, 240)))] if extra_tag else []):
        tw = d.textlength(t, font=fg)
        if x + tw + 14 > w - 10: x = 16
        d.rounded_rectangle((x, 14, x + tw + 14, 33), 10, fill=bgc, outline=bd, width=1)
        d.text((x + 7, 17), t, font=fg, fill=fg_c); x += tw + 22
