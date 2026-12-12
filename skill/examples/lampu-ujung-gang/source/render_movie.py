import os,sys,subprocess,time,json
sys.path.insert(0,'/home/user/lampu_revisi');from build_scene import scene
root='/home/user/lampu_revisi';original='/home/user/lampu_gang';ff='/home/user/temp-ff/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2';renderer='/home/user/jolteon-rust/target/release/jolteon';png=root+'/work.png';jolt=root+'/work.jolt';out=root+'/silent.mp4';log=open(root+'/encoder.log','w')
cmd=[ff,'-y','-loglevel','warning','-f','image2pipe','-framerate','60','-vcodec','png','-i','pipe:0','-c:v','libx264','-preset','ultrafast','-crf','19','-pix_fmt','yuv420p','-r','60','-movflags','+faststart',out]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=log);nan_ok=0;strict_fail=0;start=time.time()
try:
 for f in range(1800):
  with open(jolt,'w') as h:h.write(scene(f))
  res=subprocess.run([renderer,'eval',jolt,'--no-strict','--out',png],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  if res.returncode!=0 or not os.path.exists(png):raise RuntimeError(f'frame {f}: '+(res.stderr+res.stdout)[-1200:].decode(errors='replace'))
  line=res.stdout.decode(errors='replace');nan_ok+=int('nan=0' in line);strict_fail+=int('strict=FAIL' in line)
  with open(png,'rb') as img:p.stdin.write(img.read())
  if f%100==0:print(f'frame {f}/1800 elapsed {time.time()-start:.1f}s',flush=True)
 p.stdin.close();status=p.wait()
 if status:raise RuntimeError('ffmpeg encoding failed '+str(status))
finally:
 if p.poll() is None:p.kill()
 log.close()
 if os.path.exists(png):os.remove(png)
print('VIDEO_RENDERED',flush=True)
cmd=[ff,'-y','-loglevel','warning','-i',out]
for i in range(1,6):cmd+=['-i',f'{original}/audio{i}.wav']
cmd+=['-filter_complex','[1:a]adelay=200|200[a1];[2:a]adelay=6200|6200[a2];[3:a]adelay=12200|12200[a3];[4:a]adelay=20200|20200[a4];[5:a]adelay=24400|24400[a5];[a1][a2][a3][a4][a5]amix=inputs=5:normalize=0,apad[m]','-map','0:v','-map','[m]','-c:v','copy','-c:a','aac','-t','30','-movflags','+faststart','/home/user/Lampu-Ujung-Gang-Revisi-2.mp4']
subprocess.run(cmd,check=True)
with open(root+'/render-report.json','w') as h:json.dump({'frames':1800,'fps':60,'resolution':'720x1280','rendered_frames_nan_zero':nan_ok,'renderer_strict_fail_frames':strict_fail,'strict_gate_note':'Renderer strict oracle flags frame-border cropping and/or object occlusion, which includes intended environment; not an all-clear. No full collision audit.','tools':'Jolteon Rust CPU renderer, Sculta lamp meshes, Blender for pose export, FFmpeg for muxing','limits':'Visual inspection is limited to sampled frames; The interior is a larger modeled room; its unseen areas and full-room usability are not audited. Door rotates. No comprehensive body/door collision audit. Motion and shading are stylized. Target 90% similarity not validated.'},h,indent=2)
print('FINISHED',flush=True)
