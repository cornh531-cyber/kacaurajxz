import os,sys,json,struct,re,math,hashlib
sys.path.insert(0,'/home/user/lampu_revisi');from build_scene import scene
ROOT='/home/user/lampu_revisi'
def gltf(path):
 with open(path,'rb') as f:
  head=f.read(20);n=struct.unpack_from('<I',head,12)[0];return json.loads(f.read(n))
walk=[gltf(f'{ROOT}/assets/walk_{i:02}.glb') for i in range(60)]
unique=len({hashlib.sha256(open(f'{ROOT}/assets/walk_{i:02}.glb','rb').read()).hexdigest() for i in range(60)})
records=[]
for f in range(330):
 x=-1.45+(2.65/5.75)*f/60
 nodes=walk[f%60]['nodes']
 for side in (-1,1):
  ob=next(n for n in nodes if n.get('name')==f'Dimas planted shoe {side}')
  local=ob.get('translation',[0,0,0]);phase=(f+(0 if side==-1 else 30))%60
  records.append((f,side,phase<36,x+local[2],local[1]-.08))
max_slip=0;bad=[];prev={}
for f,side,stance,x,z in records:
 if stance:
  if side in prev and prev[side][0]==f-1:max_slip=max(max_slip,abs(x-prev[side][1]))
  if abs(z)>.005:bad.append((f,side,z))
  prev[side]=(f,x)
 else:prev.pop(side,None)
h=gltf(f'{ROOT}/assets/neighbor.glb');head=next(n for n in h['nodes'] if n.get('name')=='Bu Rini head');geom=json.load(open(ROOT+'/knock_geometry.json'))
report={'walk_pose_files_unique_of_60':unique,'approach_stance_max_horizontal_displacement_per_frame_m':max_slip,'approach_stance_height_flags':len(bad),'neighbor_head_scale_gltf':head.get('scale',[1,1,1]),'knock_approx_min_gap_m':1.14-(geom['required_y_offset']+geom['hand_ymax_max']),'review_scope':'Approach frames 0-329 foot nodes only; approximate hand AABB before import; manual 8 stills. Not a full mesh collision check, no claim of zero sliding on turns/deceleration, no guarantee of reference similarity.'}
json.dump(report,open(ROOT+'/audit-preflight.json','w'),indent=2);print(json.dumps(report,indent=2))
