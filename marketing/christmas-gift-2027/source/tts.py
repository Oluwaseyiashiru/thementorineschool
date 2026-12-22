import sys,json,time,os
L={'0':"You save the videos. You plan to start. Then December comes again, and you are in the same place.",
'1':"Most good courses cost too much right now, or dump everything on you at once.",
'2':"Pick any one course, out of fifty-three. Tech, design, marketing, business, support, or no-code.",
'3':"It is yours from the first of January, to the first of December, twenty twenty-seven. Hands-on work in every part, a capstone project, and a verified certificate when you complete it.",
'4':"You give any amount, from one thousand naira. And you get the very same lessons, whatever you give.",
'5':"There are one hundred seats for each course, and claims close on the third of January.",
'6':"Or tap the link, pick your course, and make twenty twenty-seven the year you finally learn the skill.",
'7':"So, comment the word gift. Right now!",
'8':"Pick any one course, from one thousand naira, and it is yours for all of twenty twenty-seven. Claim yours by the third of January.",
'd0':"Meet Daniel. Every single day, three hours in Lagos traffic.",
'd4':"So Daniel joined The Mentorine School. Over forty career tracks, in tech, design, marketing, business and support.",
'd5':"He chose Data Analyst and learned at his own pace. Guided parts, practical work in every one, and a capstone project for his portfolio.",
'd6':"When he finished, he got a verified certificate to show employers.",
'd8':"Your remote career starts here. Start free for seven days, with any one course. Visit the mentorine school dot com, or chat with admissions on WhatsApp.",
'm2':"Remote work is real. What you need is a skill that people will pay for.",
'm3':"At The Mentorine School, there are over forty career tracks to choose from. Virtual assistant, data, design, social media, project management, and many more.",
'm4':"Joy chose Virtual Assistant. She learned at her own pace, did a practical in every part, built a capstone for her portfolio, and earned a verified certificate.",
'm7':"Whatever you want to do, there is a track for you. Start free for seven days, with any one course. Register today at the mentorine school dot com."}
json.dump(L,open('voice/lines.json','w'))
if __name__=='__main__' and len(sys.argv)>1:
    import torch,torchaudio; torch.set_num_threads(4)
    from chatterbox.tts import ChatterboxTTS
    m=ChatterboxTTS.from_local('voice/ckpt','cpu'); m.prepare_conditionals('voice/ref.wav',exaggeration=.6)
    for take in map(int,sys.argv[1].split(',')):
        for k in (sys.argv[2].split(',') if len(sys.argv)>2 else ['7','6',*[x for x in L if x not in '76']]):
            f=f'voice/t{take}_{k}.wav'
            if os.path.exists(f): continue
            torch.manual_seed(100*take+list(L).index(k)); t=time.time()
            w=m.generate(L[k],exaggeration=.6,cfg_weight=.5,temperature=.7)
            torchaudio.save(f,w,m.sr); print(take,k,round(w.shape[1]/m.sr,2),'s audio in',round(time.time()-t),flush=True)
