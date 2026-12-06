# Photo-scaled ESTIMATES (never measurements). Pixel picks chosen by eye on gridded crops.
import json, os
from PIL import Image, ImageDraw
S='<scratchpad>/est/'
OUT=os.path.expanduser('docs/design/onshape-notes/addons/carmount/r1/research/cars/estimates/')
TGT='https://target.scene7.com/is/image/Target/'
# each photo: file, url, scale ref (two points, known inches, source), measured lines
P={
 'dune_side':dict(f=S+'dl/t/dune_01.jpg',url=TGT+'GUEST_66cd55bd-dee5-415b-8753-13753f7033c6',
   ref=((140,1000),(1305,1000),51.18,'overall D 51.18 in (Target listing tcin 1015752153)'),
   lines={'ground_to_seat_est':((560,1240),(560,905)),'ground_to_floor':((700,1240),(700,1000)),
          'seat_to_sidewall_top':((470,905),(470,845)),'seat_to_headrest_top':((240,905),(240,690)),
          'seat_to_rear_body_top':((180,905),(180,795)),'rearwall_to_dash':((290,880),(900,880)),
          'check_rear_tire_dia':((63,1080),(383,1080))}),
 'dune_front':dict(f=S+'dl/t/dune_04.jpg',url=TGT+'GUEST_f1102e67-f5cb-4359-8c66-c58c5bb4aad8',
   ref=((245,1060),(1085,1060),29.72,'overall W 29.72 in (Target listing)'),
   lines={'cockpit_width_inner_walls':((320,760),(850,760))}),
 'jeep_back':dict(f=S+'dl/man/hb-10.png',url='https://service.mattel.com/instruction_sheets/BCK85-3L.pdf (p.10, step 7 BACK VIEW drawing)',
   ref=((175,600),(512,600),30.5,'overall W 30.5 in (retailer; Best Buy says 25.2 - conflict)'),
   lines={'body_outer_width':((213,520),(480,520)),'ground_to_tub_top':((345,657),(345,495)),'check_tire_dia':((190,545),(190,657))}),
 'cla_side':dict(f=S+'dl/cla_4.jpg',url='https://assets.costway.com/media/catalog/product/1/2/12V_Kids_Ride_on_Car_1767685543849766_730992.jpg',
   ref=((195,1000),(1455,1000),43.3,'overall L 43.3 in (Costway listing)'),
   lines={'ground_to_cockpit_rim':((900,1060),(900,585)),'ground_to_seatback_top':((1280,1060),(1280,513)),
          'ground_to_sill':((800,1060),(800,965)),'dash_to_seatback':((650,620),(1240,620))}),
}
res={}
for k,p in P.items():
    im=Image.open(p['f']).convert('RGB'); d=ImageDraw.Draw(im)
    (a,b,L,src)=p['ref']; ppi=abs(b[0]-a[0])/L
    d.line([a,b],fill=(0,160,0),width=5); d.text((a[0],a[1]+8),f'SCALE {L} in = {abs(b[0]-a[0])} px ({ppi:.2f} px/in)',fill=(0,120,0))
    r={'url':p['url'],'scale_ref':src,'px_per_in':round(ppi,2),'lines_in':{}}
    for n,(u,v) in p['lines'].items():
        px=((u[0]-v[0])**2+(u[1]-v[1])**2)**.5; inch=px/ppi
        d.line([u,v],fill=(220,0,0),width=4); d.ellipse([u[0]-5,u[1]-5,u[0]+5,u[1]+5],outline='red'); d.ellipse([v[0]-5,v[1]-5,v[0]+5,v[1]+5],outline='red')
        d.text(((u[0]+v[0])//2+6,(u[1]+v[1])//2),f'{n}: {inch:.1f} in (EST)',fill=(200,0,0))
        r['lines_in'][n]=round(inch,2)
    d.text((10,10),'ESTIMATE from photo, not a measurement. Pixel picks by eye; perspective uncorrected.',fill=(0,0,0))
    im.save(OUT+'annot/'+k+'.png'); res[k]=r
json.dump(res,open(S+'measured_lines.json','w'),indent=1); print(json.dumps(res,indent=1))
