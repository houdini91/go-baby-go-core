import base64
def img(p,w='100%'): return '<img src="data:image/png;base64,%s" style="max-width:%s">'%(base64.b64encode(open(p,"rb").read()).decode(),w)
L='docs/design/onshape-notes/addons/laterals/'
qs=[
("1. Centre car-mount bolt on the purple top back", img('q1_centre_mount.png'),
 "<p>The purple <b>top back</b> part has 5 M5 holes for bolting the chair to the car's rear wall (seen here from behind). The headrest socket now covers the <b>centre</b> one (red). The other 4 (green) are kept as full holes.</p>",
 ["<b>A (recommended):</b> use the 4 remaining M5s. Two at the top corners and two lower down hold the back better than a single centre bolt would.",
  "<b>B:</b> the car needs the centre point. Then I'd add a new M5 just below the socket (about z 330) instead."]),
("2. Headrest rods going down into the chair (stage 2)", img('q2_rod_extension.png'),
 "<p>This is a cut through the top back at the rod position. Today the two Ø8 carbon rods inside the mast stop at the socket floor. Extending them down into the chair passes load from the mast into the chair more deeply, so the weak point at the socket mouth gets stiffer. My check: today's housing has material for only about <b>10–15 mm</b> (at 15 mm the back wall is thin). At 23–25 mm the hole breaks out of the back.</p>",
 ["<b>A (recommended):</b> extend by 10–15 mm inside today's housing, with nothing new behind the chair. Rods get that much longer. This needs a reprint of the top back and new gauge slots.",
  "<b>B:</b> extend by 23 mm and grow the housing behind by about 6 mm. That is still above the car-wall line (z 303+), but bulkier.",
  "<b>C:</b> leave it as is until the first load test shows whether it's needed."]),
("3. Pommel hole audit", img('q3_pommel.png','420px'),
 "<p>We checked every hole and nut pocket on the headrest (odd shapes, P1S tolerances, wall breakouts). The pommel and its mount on the chair seat haven't had that check yet. It's the same job: every hole gets checked for size, teardrop direction, wall thickness and nut fit, and I fix whatever's wrong on a branch.</p>",
 ["<b>A (recommended):</b> yes, run the audit now (an agent on a branch, then I show you).","<b>B:</b> later, after the first pommel print."]),
("4. Bolts in the wing-tip pockets on your printed chair (for the side pads)", img(L+'wing_tip_receiver.png','800px'),
 "<p>The side-pad test module slides into this pocket at the front tip of each wing and is held by the 2 M5 bolts that cross it. On your <b>printed</b> chair, are those bolts and nuts already fitted? If so, the test module only needs the bolts removed and refitted through it.</p>",
 ["Fitted: bolts and nuts are in","Empty: the holes are there but no bolts","Not sure: I'll check"]),
("5. Re-test the headrest review gallery","",
 "<p>The \"Headrest review gallery\" Part Studio (all 14 headrest variants side by side, for review only and not in the assembly) didn't load this morning because Onshape's server was overloaded. It needs a re-test on the new v1.2c code. It's a check only and uses a few API calls.</p>",
 ["<b>A (recommended):</b> re-test it now that the server is quieter.","<b>B:</b> skip it; I don't use the gallery."]),
]
h=['<!DOCTYPE html><html><head><meta charset="utf-8"><title>GbG: open decisions</title><style>body{font-family:system-ui,sans-serif;max-width:1250px;margin:24px auto;padding:0 16px;line-height:1.45;color:#222}section{border:1px solid #ddd;border-radius:10px;padding:16px 20px;margin:20px 0}h2{margin-top:0}li{margin:6px 0}.lat{background:#f3f8ff}</style></head><body>',
"<h1>GoBabyGo chair: open decisions (2026-11-17)</h1><p>Each card shows what it's about, then the options. Reply with the number and letter, for example \"1A, 2C, 3A\".</p>",
"<section class='lat'><h2>Side pads (lateral supports): v0.3 design to review</h2><p>The v0.3 design is a separate page: fixed mounts plus a flip module, with 4 fold-lock options. <a href='https://claude.ai/artifact/UdP42E88qzHMQqPECCF2QR'>Open v0.3</a>. The decisions in it are: which lock (A index plunger / B push button / C clamp knob / D lift-and-turn teeth), fold angle 45° vs 60°, and whether to start with the test module in today's pocket.</p></section>"]
for t,im,txt,opts in qs:
    h.append('<section><h2>%s</h2>%s%s<ul>%s</ul></section>'%(t,im,txt,''.join('<li>%s</li>'%o for o in opts)))
h.append('</body></html>'); open('index.html','w').write('\n'.join(h)); print('ok')
