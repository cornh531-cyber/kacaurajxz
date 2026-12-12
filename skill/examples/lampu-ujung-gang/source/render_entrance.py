import os,sys,subprocess,time
sys.path.insert(0,'/home/user/lampu_revisi');from build_scene import scene
R='/home/user/lampu_revisi'; FF='/home/user/temp-ff/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2'; J='/home/user/jolteon-rust/target/release/jolteon'
p=subprocess.Popen([FF,'-y','-loglevel','error','-f','image2pipe','-framerate','60','-vcodec','png','-i','pipe:0','-c:v','libx264','-preset','ultrafast','-crf','19','-pix_fmt','yuv420p',R+'/entrance.mp4'],stdin=subprocess.PIPE)
for f in range(1020,1212):
 open(R+'/temp-entrance.jolt','w').write(scene(f));r=subprocess.run([J,'eval',R+'/temp-entrance.jolt','--no-strict','--out',R+'/temp-entrance.png'],capture_output=True)
 if r.returncode:raise RuntimeError(r.stderr.decode()[-1000:])
 p.stdin.write(open(R+'/temp-entrance.png','rb').read())
 if f%30==0:print('frame',f,flush=True)
p.stdin.close();assert p.wait()==0
orig='/home/user/Lampu-Ujung-Gang-Revisi-2.mp4';out='/home/user/Lampu-Ujung-Gang-Perbaikan-Kedatangan.mp4'
filter='[0:v]trim=start_frame=0:end_frame=1020,setpts=PTS-STARTPTS[v0];[1:v]setpts=PTS-STARTPTS[v1];[0:v]trim=start_frame=1212:end_frame=1800,setpts=PTS-STARTPTS[v2];[v0][v1][v2]concat=n=3:v=1:a=0[v]'
subprocess.run([FF,'-y','-loglevel','error','-i',orig,'-i',R+'/entrance.mp4','-filter_complex',filter,'-map','[v]','-map','0:a:0','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',out],check=True)
print('COMPLETE',flush=True)
