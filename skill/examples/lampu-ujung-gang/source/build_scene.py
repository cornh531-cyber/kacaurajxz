import math
ROOT='/home/user/lampu_revisi';LAMP='/home/user/lampu_gang';Y=.5866004114151
def smooth(v):
 v=max(0,min(1,v));return v*v*(3-2*v)
def scene(frame,w=720,h=1280):
 t=frame/60
 # A true 60-pose walk cycle; first six seconds move exactly at its authored speed.
 v=2.65/5.75
 if t<5.5:
  x=-1.45+v*t;asset=f'walk_{frame%60:02}.glb';rot=0
 elif t<6:
  d=t-5.5;x=-1.45+v*5.5+v*(d-d*d);asset=f'walk_stop_{min(29,frame-330):02}.glb';rot=0
 elif t<7:
  x=1.20;asset=f'turn_approach_{min(59,frame-360):02}.glb';rot=0
 elif t<11:
  x=1.20;asset='stand_door.glb';rot=0
 elif t<12:
  x=1.20;asset=f'reach_{min(59,frame-660):02}.glb';rot=0
 elif t<14:
  x=1.20;asset=f'knock_{frame%60:02}.glb';rot=0
 elif t<14.5:
  x=1.20;asset=f'reach_{max(0,59-2*(frame-840)):02}.glb';rot=0
 elif t<15:
  x=1.20;asset=f'turn_retreat_{min(29,frame-870):02}.glb';rot=0
 elif t<16.95:
  x=1.20-(1.5/2.075)*(t-15);asset=f'retreat_{frame%60:02}.glb';rot=180
 elif t<17.2:
  d=t-16.95;x=1.20-(1.5/2.075)*(1.95+d-2*d*d);asset=f'retreat_stop_{min(14,frame-1017):02}.glb';rot=180
 elif t<18.2:
  x=-.30;asset=f'turn_face_{min(59,frame-1032):02}.glb';rot=0
 elif t<24:
  x=-.30;asset='stand_side.glb';rot=0
 elif t<25:
  x=-.30;asset=f'wave_{frame%60:02}.glb';rot=0
 elif t<25.8:
  x=-.30;asset=f'turn_exit_{min(47,frame-1500):02}.glb';rot=0
 elif t<29.75:
  x=-.30-(1.15/4.075)*(t-25.8);asset=f'exit_{frame%60:02}.glb';rot=180
 else:
  d=t-29.75;x=-.30-(1.15/4.075)*(3.95+d-2*d*d);asset=f'exit_stop_{min(14,frame-1785):02}.glb';rot=180
 door_p=smooth((t-17.8)/.8);theta=math.radians(75*door_p)
 # Right-hinged door, rotates toward camera; both knob and slab follow same transform.
 hx,hy=2.20,1.18;cx=hx-.75*math.cos(theta);cy=hy-.75*math.sin(theta)
 knob_x=cx-.55*math.cos(theta)+.06*math.sin(theta);knob_y=cy-.55*math.sin(theta)-.06*math.cos(theta)
 lines=[]
 def add(n,expr):lines.append(n+' = '+expr)
 add('sky','box(30,.15,12,z0=-.1) | move(0,7,0) | mat("night_sky",base=(.07,.13,.23),rough=1)')
 add('ground','box(30,18,.12,z0=-.12) | mat("paving",base=(.22,.26,.29),rough=.78,shader="g=noise(pos*2); base=base*(0.98+0.04*g)")')
 # Garden on the side and trees behind the building.
 add('garden','box(2.2,3,.045,z0=.001) | move(-3.05,1.4,0) | mat("grass",base=(.12,.29,.13),rough=.95)')
 add('tree_trunk','cyl(.11,2.8,z0=0) | move(-2.75,2.35,0) | mat("trunk",base=(.20,.11,.065),rough=.9)')
 add('tree_a','sphere(.7,z0=2.35) | move(-2.75,2.35,0) | mat("leaves",base=(.12,.32,.17),rough=.86)')
 add('tree_b','sphere(.48,z0=2.15) | move(-3.10,2.35,0) | mat("leaves2",base=(.16,.40,.18),rough=.85)')
 add('tree_c','sphere(.46,z0=2.3) | move(-2.35,2.35,0) | mat("leaves3",base=(.19,.43,.20),rough=.85)')
 add('back_tree','sphere(.72,z0=3.02) | move(2.8,3.5,0) | mat("backleaves",base=(.11,.27,.15),rough=.9)')
 # Larger actual three-dimensional interior: facade has a true doorway opening.
 add('facade_left','box(3.5,.18,3.6,z0=0) | move(-1.05,1.44,0) | mat("wall_left",base=(.69,.54,.38),rough=.82,shader="g=noise(pos*10); base=base*(0.95+0.10*g)")')
 add('facade_right','box(2.2,.18,3.6,z0=0) | move(3.30,1.44,0) | mat("wall_right",base=(.69,.54,.38),rough=.82)')
 add('facade_top','box(1.5,.18,1.1,z0=2.50) | move(1.45,1.44,0) | mat("wall_top",base=(.69,.54,.38),rough=.82)')
 add('room_floor','box(7.2,3.1,.035,z0=.001) | move(.8,3.03,0) | mat("inside_floor",base=(.40,.31,.22),rough=.8)')
 add('room_back','box(7.2,.14,3.6,z0=0) | move(.8,4.63,0) | mat("room_back",base=(.24,.29,.30),rough=.88)')
 add('room_left','box(.14,3.25,3.6,z0=0) | move(-2.80,3.02,0) | mat("room_left",base=(.46,.39,.30),rough=.85)')
 add('room_right','box(.14,3.25,3.6,z0=0) | move(4.40,3.02,0) | mat("room_right",base=(.46,.39,.30),rough=.85)')
 add('plinth_left','box(3.5,.08,.32,z0=0) | move(-1.05,1.30,0) | mat("plinth_l",base=(.38,.21,.16),rough=.8)')
 add('plinth_right','box(2.2,.08,.32,z0=0) | move(3.30,1.30,0) | mat("plinth_r",base=(.38,.21,.16),rough=.8)')
 add('roof','box(7.55,3.65,.28,z0=3.6) | move(.8,3.0,0) | mat("roof",base=(.48,.18,.12),rough=.75)')
 # Physical furniture, positioned behind the true doorway rather than painted on a flat panel.
 add('inside_table','box(1.10,.60,.08,z0=.65) | move(1.25,2.45,0) | mat("table",base=(.48,.24,.10),rough=.78)')
 for k,(xx,yy) in enumerate(((.78,2.2),(1.72,2.2),(.78,2.7),(1.72,2.7))):
  add('table_leg'+str(k),f'box(.07,.07,.65,z0=0) | move({xx},{yy},0) | mat("tableleg",base=(.34,.16,.07),rough=.8)')
 add('inside_shelf','box(.50,.30,1.65,z0=0) | move(2.20,3.20,0) | mat("shelf",base=(.30,.15,.075),rough=.75)')
 for j in range(3):add('shelf_board'+str(j),f'box(.52,.32,.05,z0={.42+j*.42:.3f}) | move(2.20,3.18,0) | mat("shelf_board",base=(.48,.26,.12),rough=.8)')
 add('inside_book1','box(.09,.12,.22,z0=.5) | move(2.13,3.02,0) | mat("book_red",base=(.65,.16,.10),rough=.8)')
 add('inside_book2','box(.09,.12,.19,z0=.5) | move(2.27,3.02,0) | mat("book_blue",base=(.14,.29,.42),rough=.8)')
 add('inside_picture','box(.50,.035,.42,z0=1.35) | move(1.20,4.50,0) | mat("picture",base=(.73,.48,.22),rough=.75)')
 add('inside_rug','box(1.15,.85,.012,z0=.025) | move(1.4,2.6,0) | mat("rug",base=(.39,.15,.12),rough=.95)')
 add('frame_left','box(.09,.12,2.50,z0=0) | move(.66,1.22,0) | mat("trim",base=(.80,.73,.62),rough=.7)')
 add('frame_right','box(.09,.12,2.50,z0=0) | move(2.24,1.22,0) | mat("trim2",base=(.80,.73,.62),rough=.7)')
 add('frame_top','box(1.67,.12,.09,z0=2.45) | move(1.45,1.22,0) | mat("trim3",base=(.80,.73,.62),rough=.7)')
 add('door',f'box(1.5,.08,2.4,z0=.02) | rot(0,0,{75*door_p:.4f}) | move({cx:.5f},{cy:.5f},0) | mat("wood",base=(.31,.14,.08),rough=.7,shader="g=noise(pos*12); base=base*(0.96+0.08*g)")')
 add('knob',f'sphere(.045,z0=.99) | move({knob_x:.5f},{knob_y:.5f},0) | mat("brass",base=(.75,.5,.12),metallic=.45,rough=.35)')
 add('window_frame','box(1.22,.08,1.1,z0=1.28) | move(-.55,1.25,0) | mat("window_trim",base=(.78,.74,.62),rough=.7)')
 add('window','box(1.02,.08,.9,z0=1.38) | move(-.55,1.17,0) | mat("window_glass",base=(.14,.31,.38),rough=.25)')
 add('window_cross','box(.035,.04,.9,z0=1.38) | move(-.55,1.12,0) | mat("window_cross",base=(.78,.74,.62),rough=.7)')
 add('pot','cyl(.19,.32,z0=0) | move(-2.07,1.08,0) | mat("pot",base=(.57,.22,.12),rough=.85)')
 add('bush','sphere(.24,z0=.30) | move(-2.07,1.08,0) | mat("bush",base=(.16,.38,.18),rough=.8)')
 add('flower','sphere(.06,z0=.65) | move(-2.07,1.08,0) | mat("flower",base=(.96,.37,.18),rough=.6)')
 for i in range(7):add('tile'+str(i),f'box(.009,5,.006,z0=0) | move({-3+i},0,0) | mat("joint",base=(.13,.15,.17),rough=.9)')
 for i in range(4):add('row'+str(i),f'box(8,.009,.006,z0=0) | move(0,{-2+i},0) | mat("jointb",base=(.13,.15,.17),rough=.9)')
 lampstate='on' if t>=20.2 else 'off'
 add('lamp',f'import("{LAMP}/lantern_{lampstate}.glb") | move(2.15,1.05,2.3)')
 add('boy',f'import("{ROOT}/assets/{asset}") | rot(0,0,{rot:.4f}) | move({x:.4f},{Y:.6f},0)')
 if 17.0<=t<18.1:
  # Wait behind the closed door before it begins to open.
  add('neighbor',f'import("{ROOT}/assets/neighbor_stand.glb") | move(.98,1.85,0)')
 elif 18.1<=t<19.95:
  # Walk continuously from the interior towards the doorstep.
  neighbor_y=1.85-(1.28/1.975)*(t-18.1)
  add('neighbor',f'import("{ROOT}/assets/neighbor_walk_{frame%60:02}.glb") | move(.98,{neighbor_y:.4f},0)')
 elif 19.95<=t<20.2:
  d=t-19.95;neighbor_y=1.85-(1.28/1.975)*(1.85+d-2*d*d)
  add('neighbor',f'import("{ROOT}/assets/neighbor_stop_{min(14,frame-1197):02}.glb") | move(.98,{neighbor_y:.4f},0)')
 elif 20.2<=t<20.6:
  angle=-60*smooth((t-20.2)/.4)
  add('neighbor',f'import("{ROOT}/assets/neighbor_stand.glb") | rot(0,0,{angle:.3f}) | move(.98,.57,0)')
 elif t>=20.6:
  add('neighbor',f'import("{ROOT}/assets/neighbor.glb") | move(.98,.57,0)')
 add('environment','env("studio_soft",ev=-.45)')
 add('key','area_light("key",size=(5,4),power=45,color=(.52,.64,.94),pos=(-2,-4,6)) | aim(boy,az=-35,el=55,dist=8)')
 add('room_light','point_light("room_light",pos=(1.5,2.3,2.8),power=18,color=(1,.72,.42),radius=.25)')
 if t>=20.2:add('porch_light','point_light("porch",pos=(2.1,.6,2.45),power=140,color=(1,.58,.20),radius=.2)')
 focus1=smooth((t-10.3)/.8)*(1-smooth((t-14.2)/.8))
 focus2=smooth((t-17.5)/.6)*(1-smooth((t-20.2)/.7))
 focus=max(focus1,focus2);camx=.60*focus;fov=40-8*focus
 add('cam',f'camera(fov={fov:.3f},pos=({camx:.3f},-13,4.4),target=({camx:.3f},.5,1.3))')
 lines.append(f'render(engine="realtime",res=({w},{h}),taa=1,tone="agx",strict=false)')
 return '\n'.join(lines)+'\n'
if __name__=='__main__':
 import sys
 print(scene(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 720,int(sys.argv[3]) if len(sys.argv)>3 else 1280))
