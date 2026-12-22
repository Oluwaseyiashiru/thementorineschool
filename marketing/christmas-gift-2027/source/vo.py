import subprocess,os,json
L=["You save the videos. You plan to start. Then December comes again, and you are in the same place.",
"Most good courses cost too much right now, or dump everything on you at once.",
"Pick any one course, out of fifty-three. Tech, design, marketing, business, support, or no-code.",
"It is yours from the first of January, to the first of December, 2027. Hands-on work in every part, a capstone project, and a verified certificate when you complete it.",
"You give any amount, from one thousand naira. And you get the very same lessons, whatever you give.",
"There are one hundred seats for each course, and claims close on the third of January.",
"Or tap the link, pick your course, and make 2027 the year you finally learn the skill."]
D=[]
for i,t in enumerate(L):
    f=f'k/vo/{i}'
    subprocess.run(['edge-tts','--proxy',os.environ['HTTPS_PROXY'],'--voice','en-NG-EzinneNeural','--rate=+7%','--text',t,'--write-media',f+'.mp3'],check=True,capture_output=True,env=dict(os.environ,SSL_CERT_FILE='/root/.ccr/ca-bundle.crt'))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f+'.mp3','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16:TP=-2','-ar','48000','-ac','1',f+'.wav'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f+'.wav','-ar','16000',f+'_16.wav'],check=True)
    D.append(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f+'.wav'],capture_output=True,text=True).stdout))
json.dump(D,open('k/vo/d.json','w')); print([round(d,2) for d in D],sum(D))
