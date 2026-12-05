import json, os
import numpy as np, trimesh
S='<scratchpad>/est/'
OUT=os.path.expanduser('docs/design/onshape-notes/addons/carmount/r1/research/cars/estimates/')
cars={c['id']:c for c in json.load(open(OUT+'../cars.json'))}
ML=json.load(open(S+'measured_lines.json'))
def E(v,pm,basis,src=None,status='ESTIMATE_PHOTO'): return dict(v=round(v,1),pm=round(pm,1),unit='in',status=status,basis=basis,src=src)
def A(v,pm,basis): return E(v,pm,basis,None,'ESTIMATE_ANALOGY')
dS,dF,jB,cS=ML['dune_side'],ML['dune_front'],ML['jeep_back'],ML['cla_side']
R={}
# ---- photo-scaled cars
R['pw_dune_racer_12v']=dict(
 width=E(dF['lines_in']['cockpit_width_inner_walls']*1.04,1.5,'front view, inner side walls at seat-back height, scaled by overall W 29.72; +4% for seat sitting behind the wheel plane',dF['url']),
 sidewall_above_seat=E(dS['lines_in']['seat_to_sidewall_top'],1.5,'side view, side-panel top minus estimated seat line (seat hidden by body)',dS['url']),
 length_rear_wall_to_dash=E(dS['lines_in']['rearwall_to_dash'],2.5,'side view, seat-back front face to firewall/steering column base',dS['url']),
 seat_above_floor=E(dS['lines_in']['ground_to_seat_est']-dS['lines_in']['ground_to_floor'],1.5,'side view, estimated seat line minus footwell floor top',dS['url']),
 rear_wall_above_seat=E(dS['lines_in']['seat_to_headrest_top'],1.5,'side view, seat-back headrest-loop top above seat line; solid rear body top is only '+str(dS['lines_in']['seat_to_rear_body_top'])+' in',dS['url']),
 note='Scale cross-check: rear tyre comes out %.1f in dia; if the real tyre is ~12-13 in, all Dune numbers are ~10%% high. Overall D 51.18 in is the 2024+ Target listing (tcin 1015752153); older FLR09/BCK89 listings differ.'%dS['lines_in']['check_rear_tire_dia'])
jw=jB['lines_in']['body_outer_width']
R['pw_jeep_wrangler_12v']=dict(
 width=E(jw-2.0,2.5,'manual BACK VIEW drawing: tub outer width %.1f in minus ~1 in wall each side; scale by W 30.5 (Best Buy 25.2 conflict -> could be 4 in smaller)'%jw,jB['url']),
 sidewall_above_seat=E(jB['lines_in']['ground_to_tub_top']-10.5,2.0,'tub top %.1f in above ground (manual back view) minus ASSUMED seat 10.5 in above ground'%jB['lines_in']['ground_to_tub_top'],jB['url']),
 length_rear_wall_to_dash=A(22,3,'jeep-class analogy (no orthographic side photo found)'),
 seat_above_floor=A(5,1.5,'jeep-class analogy'),
 rear_wall_above_seat=E(6,1.5,'replacement-seat listing backrest 6 in (low confidence) - seat back is the rear wall; roll bar not counted',None,'ESTIMATE_LISTING'),
 note='Manual drawing tyre comes out %.1f in dia -> the 30.5 in W likely includes something beyond the tyres or the drawing is not true scale; width +/- reflects this.'%jB['lines_in']['check_tire_dia'])
R['costway_mercedes_amg_cla45_12v']=dict(
 width=A(cars['costway_mercedes_amg_cla45_12v']['overall']['W']['v']*0.66,1.5,'sports-class analogy: 0.66 x overall W 24 (seat 13 in wide fits)'),
 sidewall_above_seat=E(cS['lines_in']['ground_to_cockpit_rim']-(cS['lines_in']['ground_to_seatback_top']-9.5),2.0,'side view: cockpit rim %.1f in above ground minus seat line (seat-back top minus listing backrest 9.5 in)'%cS['lines_in']['ground_to_cockpit_rim'],cS['url']),
 length_rear_wall_to_dash=E(cS['lines_in']['dash_to_seatback'],2.5,'side view: windscreen base to seat-back',cS['url']),
 seat_above_floor=E(cS['lines_in']['ground_to_seatback_top']-9.5-cS['lines_in']['ground_to_sill']-0.75,2.0,'seat line minus sill height minus ~0.75 in floor skin',cS['url']),
 rear_wall_above_seat=E(9.5,1.0,'listing backrest height 9.5 in (seat back = rear wall)',None,'ESTIMATE_LISTING'))
# ---- analogy cars (no usable orthographic photo in time box)
cls={'sports':(0.66,7,20,5,9.5),'suv':(0.66,7,20,5,9.5),'jeep':(0.70,5,22,5,9),'truck':(0.70,6,21,5,9),'utv':(0.64,3.5,26,4.5,9),'buggy':(0.64,3,26,4,9)}
for cid in ['pw_lightning_mcqueen_12v','pw_barbie_jeep_wrangler_12v','pp_jd_gator_xuv_12v','pp_polaris_rzr900_12v','bcp_jumbo_jeep_truck_12v','bcp_land_rover_discovery_2seat_12v','bcp_chevrolet_silverado_12v','costway_lamborghini_veneno_4wd_12v','generic_porsche_718_spyder_12v','costway_offroad_ty327424_12v']:
    c=cars[cid]; k=c['kind']; f,sw,L,sh,rw=cls[k]; W=c['overall']['W']['v']
    w=W*f; sw_=(c['seat'].get('width') or {}).get('v')
    if sw_ and sw_+2>w: w=sw_+2
    br=(c['seat'].get('backrest_height') or {}).get('v')
    R[cid]=dict(width=A(w,2.5,'%s-class ratio %.2f x overall W %.1f (calibrated on Dune/Jeep/CLA estimates)%s'%(k,f,W,'; raised to seat W + 2' if sw_ and sw_+2>W*f else '')),
      sidewall_above_seat=A(sw,2.5,k+'-class analogy'),length_rear_wall_to_dash=A(L,3.5,k+'-class analogy'),
      seat_above_floor=A(sh,2,k+'-class analogy'),
      rear_wall_above_seat=(E(br,1.5,'listing backrest height',None,'ESTIMATE_LISTING') if br else A(rw,2.5,k+'-class analogy')))
R['pw_barbie_jeep_wrangler_12v']=dict(R['pw_jeep_wrangler_12v'],note='Same BCK85-family body assumed; copied from pw_jeep_wrangler_12v.')
for cid,r in R.items():
    c=cars[cid]; u=c.get('under_seat',{}).get('battery_location','?')
    r['name']=c['name']; r['seats']=c['seats']; r['overall_in']={k:(v or {}).get('v') for k,v in c['overall'].items()}
    r['seat_removed']=dict(opening_W=A(r['width']['v']-2,3,'no seat-removed photo with scale found; ASSUMED opening = cockpit width - 2 in'),
        opening_L=A(min(14,r['length_rear_wall_to_dash']['v']*0.55),3,'ASSUMED ~ seat depth'),ledge_width=A(0.75,0.5,'ASSUMED moulded ledge/rim'),
        note='No photo found that shows the seat-removed recess with a known scale; all seat-removed values are placeholders.')
    loc=u.lower()
    r['battery']=dict(location=('front/hood' if ('front' in loc or 'hood' in loc) and 'not' not in loc.split('front')[0][-5:] else 'rear' if loc.startswith('rear') else 'under seat' if 'under the seat' in loc or 'under seat' in loc or 'directly under' in loc else 'unknown'),src_text=u[:200])
R['pw_jeep_wrangler_12v']['battery']['location']='front/hood'
json.dump(R,open(OUT+'estimates.json','w'),indent=1)
# ---- meshes (mm). origin: x car centreline, y=0 rear-wall front face (+y to dash), z=0 cockpit floor
I=25.4; T=0.4*I
def box(x0,x1,y0,y1,z0,z1):
    b=trimesh.creation.box(extents=[x1-x0,y1-y0,z1-z0]); b.apply_translation([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]); return b
rows=[]
for cid,r in R.items():
    W=r['width']['v']*I; L=r['length_rear_wall_to_dash']['v']*I; sh=r['seat_above_floor']['v']*I
    sw=r['sidewall_above_seat']['v']*I; rw=r['rear_wall_above_seat']['v']*I
    D=min(14*I,0.55*L)
    common=[box(-W/2-T,W/2+T,-T,L,-T,0),                       # floor
            box(-W/2-T,-W/2,-T,L,0,sh+sw), box(W/2,W/2+T,-T,L,0,sh+sw),   # side walls
            box(-W/2,W/2,-T,0,0,sh+rw),                          # rear wall / seat back
            box(-W/2,W/2,L,L+T,0,sh+sw)]                         # dash/footwell end
    seat=box(-W/2,W/2,0,D,0,sh)
    ow=r['seat_removed']['opening_W']['v']*I; ol=r['seat_removed']['opening_L']['v']*I; lw=r['seat_removed']['ledge_width']['v']*I
    ledge=[box(-W/2,W/2,0,lw,sh-T,sh), box(-W/2,W/2,ol-lw,ol,sh-T,sh), box(-W/2,-W/2+lw+(W-ow)/2,0,ol,sh-T,sh), box(W/2-lw-(W-ow)/2,W/2,0,ol,sh-T,sh)]
    a=trimesh.util.concatenate(common+[seat]); b=trimesh.util.concatenate(common+ledge)
    a.export(OUT+f'stl/{cid}_with_seat.stl'); b.export(OUT+f'stl/{cid}_without_seat.stl')
    rows.append((cid,a))
# contact sheet
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
n=len(rows); cols=4; fig=plt.figure(figsize=(16,4*((n+cols-1)//cols)))
for i,(cid,m) in enumerate(rows):
    ax=fig.add_subplot((n+cols-1)//cols,cols,i+1,projection='3d')
    ax.add_collection3d(Poly3DCollection(m.vertices[m.faces],facecolor=(0.55,0.7,0.9,0.55),edgecolor=(0.2,0.2,0.3,0.25),linewidth=0.2))
    mn,mx=m.bounds; c=(mn+mx)/2; s=(mx-mn).max()/2
    ax.set_xlim(c[0]-s,c[0]+s); ax.set_ylim(c[1]-s,c[1]+s); ax.set_zlim(c[2]-s,c[2]+s); ax.view_init(25,-125)
    r=R[cid]; ax.set_title(f"{cid}\nW {r['width']['v']}±{r['width']['pm']}  L {r['length_rear_wall_to_dash']['v']}  seat {r['seat_above_floor']['v']}  rear {r['rear_wall_above_seat']['v']} in\n[{r['width']['status'].replace('ESTIMATE_','')}]",fontsize=7)
    ax.set_axis_off()
fig.suptitle('ESTIMATED cockpit shells (with seat) - approximate, not measured. Units in titles: inches.',fontsize=11)
plt.tight_layout(); plt.savefig(OUT+'contact_sheet.png',dpi=90)
for cid,r in R.items(): print(f"{cid:38s} W {r['width']['v']:5}±{r['width']['pm']:<4} side {r['sidewall_above_seat']['v']:4} L {r['length_rear_wall_to_dash']['v']:5} seat {r['seat_above_floor']['v']:4} rear {r['rear_wall_above_seat']['v']:4} batt {r['battery']['location']:10} {r['width']['status']}")
