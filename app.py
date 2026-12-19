"""ChemBio Guide Pro | Streamlit entry point."""
import random
import io
import html
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import streamlit as st
from data import BAB, TEORI_BAB, EXP, BAHAN, BANK_SOAL, KUIS, KUIS_ARSIP
from quiz import QUESTIONS, grade
import calculations as calc
from ui import CSS, hero, section, bullets

st.set_page_config(page_title='ChemBio Guide | Bioorganic Chemistry', page_icon='🧪', layout='wide')
st.markdown(CSS, unsafe_allow_html=True)
PAGES=['Dashboard','Learn','Practice','Calculate','Safety','Evaluate','Fun Lab Zone','About']
S=st.session_state
for key, val in {'nav':'Dashboard','visited':set(),'completed':set(),'checks':{},'observations':{},'computed':set(),'safety_seen':set(),'quiz_history':[],'quiz_results':{},'fun_done':set(),'fortune':'Klik tombol untuk memperoleh fakta baru.'}.items():
    if key not in S: S[key]=val

def navigate(page): S.nav=page

def module_picker(prefix):
    a,b=st.columns([1,2]); bab=a.selectbox('Bab',list(BAB),key=prefix+'_bab')
    n=b.selectbox('Percobaan',list(BAB[bab]),format_func=lambda i:f'{i:02d}  {EXP[i]["judul"]}',key=prefix+'_exp_'+bab)
    return bab,n,EXP[n]

def show_text(label, value):
    st.markdown('**'+label+'**'); st.markdown(value or '*Belum tercantum pada materi sumber.*')

def download_csv(df,name):
    st.download_button('Unduh CSV',df.to_csv(index=False).encode('utf-8-sig'),name,mime='text/csv',key='download_'+name)

def home():
    hero('Explore. Practice. Understand.','Ruang belajar digital Kimia Bioorganik — dari konsep biomolekul hingga evaluasi dan pengolahan hasil praktikum.','POLITEKNIK AKA BOGOR / BIOORGANIC CHEMISTRY')
    cols=st.columns(4)
    for c,(label,value) in zip(cols,[('Bab pembelajaran',len(BAB)),('Modul percobaan',len(EXP)),('Kalkulator',7),('Soal interaktif',len(QUESTIONS))]): c.metric(label,value)
    st.markdown('### Ruang belajar')
    items=[('Learn','01 / LEARN','Pahami konsep, tujuan dan prinsip dari 30 percobaan.'),('Practice','02 / PRACTICE','Siapkan alat, bahan dan dokumentasikan pengamatan.'),('Calculate','03 / CALCULATE','Hitung parameter dengan validasi dan rumus.'),('Safety','04 / SAFETY','Pelajari risiko, APD dan cara menemukan SDS.'),('Evaluate','05 / EVALUATE','Uji pemahaman dengan skor dan pembahasan.'),('Fun Lab Zone','06 / DISCOVER','Jelajahi enam aktivitas pembelajaran ringan.')]
    for row in range(0,len(items),3):
        for c,(page,title,desc) in zip(st.columns(3),items[row:row+3]):
            with c.container(border=True):
                st.markdown(f'<div class="kicker2">{title}</div>',unsafe_allow_html=True);st.subheader(page);st.write(desc);st.button('Buka '+page,key='home_'+page,on_click=navigate,args=(page,),use_container_width=True)
    st.markdown('### Progres sesi belajar')
    a,b,c=st.columns(3);a.metric('Modul dipelajari',f'{len(S.visited)}/30');b.metric('Checklist selesai',f'{len(S.completed)}/30');c.metric('Kuis diselesaikan',len(S.quiz_history));st.progress(len(S.visited)/len(EXP))
    st.caption('Progres hanya tersimpan selama sesi browser aktif. Versi akademik pengembangan; bukan pengganti SOP laboratorium.')

GLOSSARY={'Titik isoelektrik (pI)':'pH saat muatan bersih molekul bernilai nol.','Denaturasi':'Perubahan konformasi makromolekul yang dapat memengaruhi fungsi.','Holoenzim':'Apoenzim beserta kofaktor yang diperlukan untuk aktivitas.','Zwitterion':'Molekul yang memiliki muatan positif dan negatif sekaligus.','Bilangan asam':'mg KOH untuk menetralkan asam lemak bebas dalam 1 g sampel.','Bilangan peroksida':'Indikator oksidasi primer minyak atau lemak.','Fitoestrogen':'Senyawa tumbuhan dengan aktivitas estrogenik.','Glikosidik':'Ikatan kovalen yang menghubungkan gugus gula dengan gugus lain.','Biuret':'Uji kompleks ion tembaga dengan ikatan peptida dalam kondisi basa.','SDS':'Safety Data Sheet atau lembar data keselamatan produk.'}

def learn():
    hero('Learning library','Pahami konsep, jelajahi percobaan, dan cari istilah yang relevan.','01 / LEARN')
    q=st.text_input('Pencarian materi',placeholder='Contoh: Biuret, lipid, enzim, kolesterol').strip().casefold()
    if q:
        hits=[(i,e['judul']) for i,e in EXP.items() if q in str(e).casefold()]; chapters=[b for b,t in TEORI_BAB.items() if q in (b+' '+t).casefold()]; terms=[(k,v) for k,v in GLOSSARY.items() if q in (k+' '+v).casefold()]
        with st.container(border=True):
            st.write(f'**{len(hits)} percobaan · {len(chapters)} bab · {len(terms)} istilah**')
            for i,title in hits: st.markdown(f'- {i:02d} — {title}')
            for b in chapters: st.markdown('- Dasar teori: '+b)
            for k,v in terms: st.markdown(f'**{k}** — {v}')
            if not (hits or chapters or terms): st.info('Tidak ditemukan. Gunakan kata kunci lain.')
    bab,n,e=module_picker('learn');st.subheader(f'{n:02d} / {e["judul"]}')
    t1,t2,t3=st.tabs(['Konsep & teori','Panduan ringkas','Glosarium'])
    with t1:
        a,b=st.columns(2)
        with a.container(border=True): show_text('Tujuan',e['tujuan'])
        with b.container(border=True): show_text('Prinsip',e['prinsip'])
        with st.expander('Dasar teori bab',expanded=True): st.markdown(TEORI_BAB[bab])
        with st.expander('Reaksi / konsep kimia'): show_text('Reaksi',e['reaksi'])
    with t2:
        if e.get('catatan'): st.warning(e['catatan'])
        st.caption('Ringkasan materi sumber. Verifikasi dengan diktat dan instruktur sebelum bekerja.')
        a,b=st.columns(2)
        with a: st.markdown('**Alat**');bullets(e['alat'])
        with b: st.markdown('**Bahan**');bullets(e['bahan'])
        st.button('Buka panduan Practice',on_click=navigate,args=('Practice',),key='learn_practice')
    with t3:
        for k,v in GLOSSARY.items(): st.markdown(f'**{k}** — {v}')
    if st.button('Tandai modul telah dipelajari',type='primary',key=f'learn_done_{n}'):
        S.visited.add(n);st.success('Progres modul tersimpan.')
    if n in S.visited: st.caption('Modul ini sudah ditandai dipelajari.')


def practice():
    hero('Practicum workspace','Checklist persiapan, prosedur, dan lembar observasi dalam satu ruang kerja.','02 / PRACTICE')
    bab,n,e=module_picker('practice');st.subheader(f'{n:02d} / {e["judul"]}')
    st.warning('Materi prosedur diwarisi dari program kelompok dan belum diverifikasi terhadap diktat final. Jalankan eksperimen hanya dalam laboratorium terawasi, sesuai SOP dan SDS produk.')
    tabs=st.tabs(['Checklist','Prosedur','Lembar observasi'])
    items=[('alat',x) for x in e['alat']]+[('bahan',x) for x in e['bahan']]
    with tabs[0]:
        selected=S.checks.setdefault(n,set()); a,b=st.columns(2)
        for group,col in [('alat',a),('bahan',b)]:
            with col:
                st.markdown('**'+group.title()+'**')
                for i,(kind,label) in enumerate(items):
                    if kind!=group:continue
                    checked=st.checkbox(label,value=i in selected,key=f'prep_{n}_{i}')
                    if checked:selected.add(i)
                    else:selected.discard(i)
        count=len(selected);total=len(items);st.progress(count/total if total else 0,text=f'{count}/{total} item disiapkan')
        if total and count==total:S.completed.add(n);st.success('Checklist alat dan bahan lengkap. Tetap konfirmasi kesiapan dengan instruktur.')
        else:S.completed.discard(n)
    with tabs[1]:
        if e.get('catatan'):st.warning(e['catatan'])
        if e['langkah']:
            for i,x in enumerate(e['langkah'],1): st.markdown(f'**{i:02d}.** {x}')
        else:st.info('Prosedur belum tersedia.')
        if e.get('tabel_ref'):st.dataframe(pd.DataFrame(e['tabel_ref']),hide_index=True,use_container_width=True)
    with tabs[2]:
        rows=e.get('pengamatan',[])
        if rows:
            initial=pd.DataFrame(rows).fillna('').astype(str)
            # Only allow editing columns containing blank observation cells; preserve source labels/reference values.
            editable=[c for c in initial.columns if (initial[c]=='').any()]
            base=S.observations.get(n,initial)
            if editable:
                editor_key=f'obs_editor_{n}'
                seed_key=f'obs_seed_{n}'
                if editor_key not in S or seed_key not in S: S[seed_key]=base.copy()
                seed=S[seed_key]
                with st.form(f'observation_form_{n}'):
                    result=st.data_editor(seed,disabled=[c for c in seed.columns if c not in editable],hide_index=True,use_container_width=True,key=f'obs_editor_{n}')
                    saved=st.form_submit_button('Simpan observasi sesi')
                if saved:S.observations[n]=result.copy();st.success('Observasi disimpan selama sesi.')
                download_csv(S.observations.get(n,initial),f'pengamatan_{n:02d}.csv')
            else:st.dataframe(base,hide_index=True,use_container_width=True);download_csv(base,f'pengamatan_{n:02d}.csv')
            st.caption('Tidak ada data pengamatan sintetis yang ditambahkan. Isi dengan hasil pengukuranmu sendiri.')
        else:st.info('Format pengamatan belum tersedia di materi sumber.')


def number(label,value,key):return st.number_input(label,min_value=0.0,value=float(value),format='%.4f',key=key)

def calculate():
    hero('Analytical calculator','Perhitungan transparan, pemeriksaan input, dan hasil siap diekspor.','03 / CALCULATE')
    names=['Bilangan asam & FFA','Bilangan peroksida','Serat kasar','Titik isoelektrik','Protein — Biuret','Protein — Mikro Kjeldahl','Vitamin C — DCPIP']
    kind=st.selectbox('Pilih metode',names);k=names.index(kind);p='calc'+str(k)+'_'
    st.caption('Nilai awal merupakan contoh latihan, bukan hasil praktikum aktual. Konfirmasi metode, unit, dan faktor dengan diktat.')
    left,right=st.columns([1,1]); chart=None;warning=None
    with left:
        with st.container(border=True):
            st.markdown('**Input parameter**')
            def num(label,default,suffix):return number(label,default,p+suffix)
            if k==0:
                formula=r'BA=\frac{(V_s-V_b)N\times56.1}{m},\quad FFA\%=\frac{(V_s-V_b)N M}{10m}'
                v=num('Volume KOH sampel (mL)',4.9,'v');b=num('Volume blanko (mL)',0,'b');n=num('Normalitas KOH (N)',.0745,'n');m=num('Bobot sampel (g)',3.012,'m');mw=num('Massa molar asam lemak (g/mol)',282,'mw');fn=lambda:calc.acid(v,b,n,m,mw); note='M = massa molar asam lemak yang menjadi basis pelaporan FFA.'
            elif k==1:
                formula=r'PV=\frac{(V_s-V_b)N\times1000}{m}'
                v=num('Volume tiosulfat sampel (mL)',1.8,'v');b=num('Volume blanko (mL)',.37,'b');n=num('Normalitas tiosulfat (N)',.105,'n');m=num('Bobot sampel (g)',5.0025,'m');fn=lambda:calc.peroxide(v,b,n,m);note='Hasil dalam miliekuivalen per kg sampel.'
            elif k==2:
                formula=r'\%\,Serat=\frac{b-a}{m}\times100'
                a=num('a — massa wadah dan kertas (g)',40.2361,'a');b=num('b — massa wadah, kertas dan residu kering (g)',40.6623,'b');m=num('Massa sampel (g)',1.0005,'m');fn=lambda:calc.fiber(a,b,m);note='Rumus mengikuti format metode sumber, bukan metode standar dengan koreksi abu.'
            elif k==3:
                formula=r'pI=\frac{pK_{a,1}+pK_{a,2}}{2}'
                a=num('pKa lebih rendah yang mengapit bentuk netral',2.34,'a');b=num('pKa lebih tinggi yang mengapit bentuk netral',9.69,'b');fn=lambda:calc.pi(a,b);note='Pilih dua pKa yang mengapit spesies bermuatan nol. Jangan memilih pasangan hanya dari label rantai samping.'
            elif k==4:
                formula=r'A=sC+b,\quad C_{awal}=\frac{A-b}{s}\times FP'
                unit=st.selectbox('Satuan standar',['mg/L','mg/mL','µg/mL','ppm'],key=p+'unit');xs=st.text_input('Konsentrasi standar (spasi)','0 20 40 60 80 100',key=p+'x');ys=st.text_input('Absorbansi standar (spasi, desimal titik)','0.02 0.12 0.22 0.32 0.42 0.52',key=p+'y');a=num('Absorbansi sampel',.27,'a');fp=num('Faktor pengenceran',1,'fp');note='Regresi linear kuadrat terkecil; hasil mengikuti satuan konsentrasi standar.'
                def fn():
                    nonlocal chart,warning
                    x=[float(i) for i in xs.split()];y=[float(i) for i in ys.split()];values,slope,b,extra=calc.biuret(x,y,a,fp)
                    chart=go.Figure();chart.add_scatter(x=x,y=y,mode='markers',name='Standar',marker=dict(color='#007C78',size=10));xx=np.linspace(min(x),max(x),100);chart.add_scatter(x=xx,y=slope*xx+b,mode='lines',name='Regresi',line=dict(color='#102A43'));chart.add_scatter(x=[values['Konsentrasi terukur']],y=[a],mode='markers',name='Sampel',marker=dict(color='#D97706',size=11));chart.update_layout(template='plotly_white',height=330,xaxis_title=f'Konsentrasi ({unit})',yaxis_title='Absorbansi',margin=dict(l=15,r=15,t=30,b=15),legend=dict(orientation='h'))
                    messages=[]
                    if extra:messages.append('Sampel berada di luar rentang kalibrasi (ekstrapolasi).')
                    if values['R²']<.99:messages.append('R² < 0,99 (indikator skrining, bukan batas mutu universal).')
                    warning=' '.join(messages)
                    return {f'Konsentrasi terukur ({unit})':values['Konsentrasi terukur'],f'Konsentrasi awal ({unit})':values['Konsentrasi setelah pengenceran'],'R²':values['R²'],'Slope':slope,'Intersep':b}
            elif k==5:
                formula=r'\%N=\frac{(V_s-V_b)N\times14.007\times100}{m_{mg}},\quad\%Protein=\%N\times F'
                v=num('Volume HCl sampel (mL)',8,'v');b=num('Volume blanko (mL)',.2,'b');n=num('Normalitas HCl (N)',.02,'n');m=num('Massa sampel (mg)',100,'m');f=num('Faktor konversi protein',6.38,'f');fn=lambda:calc.kjeldahl(v,b,n,m,f);note='Untuk titrasi langsung HCl terhadap amonia; massa dalam mg. Faktor konversi tergantung bahan.'
            else:
                formula=r'a=\frac{m_{std}}{V_{std}-V_{b,std}},\quad A=\frac{(V_c-V_{b,c})a\times FP\times W_r}{W_c}'
                vs=num('Volume dye standar (mL)',5.05,'vs');bs=num('Blanko standar (mL)',0,'bs');vc=num('Volume dye sampel (mL)',20.6,'vc');bc=num('Blanko sampel (mL)',0,'bc');std=num('Massa askorbat dalam aliquot standar (mg)',1.02,'std');fp=num('Faktor aliquot/pengenceran sampel',10,'fp');w=num('Bobot sampel tablet (mg)',51.3,'w');wr=num('Bobot rata-rata tablet (mg)',351.3,'wr');claim=num('Klaim etiket (mg/tablet)',250,'claim');fn=lambda:calc.vitamin(vs,bs,vc,bc,std,fp,w,wr,claim);note='Masukkan massa standar dalam aliquot yang benar-benar dititrasi, bukan massa larutan stok; FP mengoreksi aliquot sampel.'
            run=st.button('Hitung hasil',type='primary',key=p+'run',use_container_width=True)
    with right:
        with st.container(border=True):
            st.markdown('**Rumus dan hasil**');st.latex(formula);st.caption(note)
            if run:
                try:
                    result=fn(); S.computed.add(kind)
                    S[p+'result_bundle']=(result,chart,warning)
                    S[p+'input_snapshot']={key:S[key] for key in S if key.startswith(p) and key not in {p+'run',p+'result_bundle',p+'input_snapshot'}}
                except (ValueError,TypeError,ArithmeticError) as err:
                    S.pop(p+'result_bundle',None);st.error(str(err))
            if p+'result_bundle' in S:
                current={key:S[key] for key in S if key.startswith(p) and key not in {p+'run',p+'result_bundle',p+'input_snapshot'}}
                if current != S.get(p+'input_snapshot'):
                    st.warning('Input berubah. Klik Hitung hasil kembali untuk menampilkan hasil terbaru.')
                    return
                result,chart,warning=S[p+'result_bundle'];st.caption('Hasil dari penekanan tombol Hitung terakhir.')
                for label,value in result.items():st.metric(label,f'{value:,.4f}')
                if warning:st.warning(warning)
                if chart is not None:st.plotly_chart(chart,use_container_width=True)
                download_csv(pd.DataFrame(list(result.items()),columns=['Parameter','Hasil']),f'hasil_{k+1}.csv')
            else:st.info('Masukkan parameter dan klik Hitung hasil.')

GHS={'GHS01':'Eksplosif','GHS02':'Mudah terbakar','GHS03':'Oksidator','GHS04':'Gas bertekanan','GHS05':'Korosif','GHS06':'Toksisitas akut','GHS07':'Iritan / berbahaya','GHS08':'Bahaya kesehatan serius','GHS09':'Bahaya lingkungan'}

def safety():
    hero('Laboratory safety','Kenali bahaya, pahami batas informasi, dan periksa SDS sesuai produk yang digunakan.','04 / SAFETY')
    st.warning('Informasi bahan dari kode lama adalah ringkasan belajar, bukan SDS resmi. Klasifikasi bergantung konsentrasi, bentuk dan produsen. Periksa SDS aktual dan SOP sebelum penggunaan.')
    a,b=st.columns(2)
    with a.container(border=True):
        st.subheader('Persiapan K3');bullets(['Kenakan jas lab, pelindung mata, alas kaki tertutup, dan sarung tangan yang kompatibel dengan bahan.','Ketahui lokasi eyewash, safety shower, jalur keluar, dan alat pemadam.','Jangan makan, minum, memipet dengan mulut, atau bekerja tanpa pengawasan.'])
    with b.container(border=True):
        st.subheader('Insiden & limbah');bullets(['Laporkan tumpahan atau paparan segera kepada instruktur.','Gunakan eyewash atau safety shower sesuai prosedur darurat saat terjadi paparan; ikuti SDS dan petugas medis.','Pisahkan limbah sesuai label dan aturan laboratorium. Jangan mencampur limbah tanpa arahan.'])
    q=st.text_input('Cari nama bahan, GHS, atau bahaya',placeholder='Contoh: metanol, korosif, GHS05').casefold().strip()
    hits=[(n,v) for n,v in BAHAN.items() if not q or q in (n+' '+' '.join(v)).casefold()]
    st.caption(f'{len(hits)} dari {len(BAHAN)} entri bahan')
    if hits:
        name=st.selectbox('Pilih bahan dari hasil pencarian',[x[0] for x in hits]);codes,hazard,handling=BAHAN[name]
        with st.container(border=True):
            st.subheader(name);st.write('**Kode GHS (data awal)**');st.write(' · '.join(f'{code.strip()} — {GHS.get(code.strip(),"Periksa SDS")}' for code in codes.split(',')));st.write('**Ringkasan bahaya:** '+hazard);st.write('**Catatan awal sumber:** '+handling)
            st.caption('Catatan di atas tidak lengkap dan tidak menggantikan instruksi penanganan, penyimpanan, pertolongan pertama, atau limbah dari SDS produk.')
            if st.button('Tandai informasi telah dibaca',key='safety_'+name): S.safety_seen.add(name);st.success('Aktivitas tercatat.')
    else:st.info('Tidak ada hasil. Coba nama bahan lain atau kode GHS.')
    st.markdown('### Sumber pencarian SDS')
    st.markdown('[Merck / Sigma-Aldrich SDS](https://www.sigmaaldrich.com/US/en/sds) · [PubChem](https://pubchem.ncbi.nlm.nih.gov/)')
    st.caption('Gunakan nomor katalog, produsen dan konsentrasi aktual untuk memilih SDS yang tepat. PubChem adalah referensi kimia umum, bukan pengganti SDS produsen. Tautan SDS produk spesifik belum tersedia pada data sumber.')
    with st.expander('Glosarium simbol GHS'):
        st.dataframe(pd.DataFrame(list(GHS.items()),columns=['Kode','Kelompok bahaya']),hide_index=True,use_container_width=True)


def evaluate():
    hero('Assessment center','Latihan interaktif dengan umpan balik, skor otomatis, dan arsip soal.','05 / EVALUATE')
    t1,t2,t3=st.tabs(['Kuis interaktif','Bank soal & arsip','Riwayat sesi'])
    with t1:
        st.caption('24 soal pilihan dari bank soal sumber, dengan kunci dan pembahasan usulan untuk latihan. Belum merupakan kunci resmi dosen.')
        group=st.selectbox('Cakupan kuis',['Semua bab']+list(BAB),key='eval_group')
        qs=[q for q in QUESTIONS if group=='Semua bab' or q['bab']==group]
        take=st.selectbox('Jumlah soal',sorted(set([min(5,len(qs)),min(10,len(qs)),len(qs)])),key='eval_take_'+group)
        config=(group,take);version=S.get('quiz_version',0)
        if S.get('quiz_config')!=config:
            S.quiz_config=config;S.quiz_version=version+1;S.quiz_active=[q['id'] for q in random.sample(qs,take)];S.quiz_results={}
        if st.button('Acak soal / mulai ulang',key='quiz_reset'):
            S.quiz_version+=1;S.quiz_active=[q['id'] for q in random.sample(qs,take)];S.quiz_results={};st.rerun()
        active=[next(q for q in qs if q['id']==qid) for qid in S.quiz_active];v=S.quiz_version
        with st.form('quiz_form_'+str(v)):
            answers={}
            for i,q in enumerate(active,1):
                st.markdown(f'**{i:02d}. {q["pertanyaan"]}**')
                answers[q['id']]=st.radio('Pilih jawaban',list(range(len(q['pilihan']))),format_func=lambda j,options=q['pilihan']:f'{chr(65+j)}. {options[j]}',index=None,key=f'answer_{v}_{q["id"]}',label_visibility='collapsed')
                st.divider()
            submitted=st.form_submit_button('Periksa jawaban',type='primary')
        if submitted:
            if any(a is None for a in answers.values()):st.warning('Jawab seluruh pertanyaan sebelum mengirim.')
            else:
                correct,total=grade(active,answers);record={'Cakupan':group,'Benar':correct,'Jumlah':total,'Skor (%)':round(100*correct/total,1)}
                S.quiz_results={'answers':dict(answers),'record':record};S.quiz_history.append(record)
        if S.quiz_results:
            record=S.quiz_results['record'];a,b,c=st.columns(3);a.metric('Skor',f'{record["Skor (%)"]}%');b.metric('Benar',record['Benar']);c.metric('Salah',record['Jumlah']-record['Benar']);st.progress(record['Benar']/record['Jumlah'])
            for q in active:
                ans=S.quiz_results['answers'][q['id']];correct=q['answer']
                with st.expander(('Benar — ' if ans==correct else 'Perlu ditinjau — ')+q['pertanyaan']):
                    st.write('Jawabanmu: '+q['pilihan'][ans]);st.write('Kunci latihan: '+q['pilihan'][correct]);st.info(q['explanation'])
            download_csv(pd.DataFrame([record]),'hasil_kuis.csv')
    with t2:
        category=st.selectbox('Jenis arsip',['Bank soal pilihan ganda','Tes formatif per bab','Kuis I & II (arsip)'])
        if category=='Bank soal pilihan ganda':
            bab=st.selectbox('Filter bab',['Semua bab']+list(BAB),key='bank_filter');filtered=[q for q in BANK_SOAL if bab=='Semua bab' or q['bab']==bab]
            st.caption(f'{len(filtered)} soal. Arsip asli tidak memiliki kunci resmi.')
            for q in filtered:
                with st.expander(q['id']+' — '+q['pertanyaan']):
                    for i,opt in enumerate(q['pilihan']):st.write(f'{chr(65+i)}. {opt}')
        elif category=='Tes formatif per bab':
            bab=st.selectbox('Bab tes formatif',list(BAB),key='formatif_filter')
            for i,(question,opts,_) in enumerate([q for q in KUIS if q[2]==bab],1):
                with st.expander(f'{i}. {question}'):
                    for j,opt in enumerate(opts):st.write(f'{chr(65+j)}. {opt}')
        else:
            for archive in KUIS_ARSIP:
                with st.expander(archive['judul']):
                    st.caption(archive['cakupan'])
                    for question in archive['daftar_soal']:
                        st.markdown('**'+question['nomor']+'**');st.write(question.get('pengantar',''))
                        for no,txt in question.get('butir',[]):st.write(no+' '+txt)
    with t3:
        if S.quiz_history:
            df=pd.DataFrame(S.quiz_history);st.dataframe(df,hide_index=True,use_container_width=True);download_csv(df,'riwayat_kuis.csv')
        else:st.info('Riwayat muncul setelah kamu menyelesaikan kuis.')


MOLECULES={'Lipid':('Cadangan energi','Trigliserida menyimpan energi; fosfolipid adalah komponen utama membran.'),'Amilosa':('Rantai glukosa','Polimer yang didominasi ikatan α-1,4.'),'Amilopektin':('Cabang pati','Polimer glukosa dengan titik cabang α-1,6.'),'Protein':('Struktur & fungsi','Rantai asam amino berikatan peptida dengan beragam fungsi.'),'Enzim':('Biokatalis','Mempercepat reaksi dengan menurunkan energi aktivasi.'),'Hormon':('Pembawa pesan','Molekul sinyal yang berinteraksi dengan reseptor target.'),'Vitamin':('Nutrien mikro','Dibutuhkan dalam jumlah kecil untuk berbagai fungsi biologis.')}
FORTUNES=['Enzim mempercepat tercapainya kesetimbangan, bukan mengubah posisi kesetimbangan.','Catat satuan sejak awal: satuan yang konsisten menghindari kesalahan besar.','Kurva kalibrasi yang baik harus ditinjau bersama rentang kerja dan residunya.','Glikosidik dan peptida adalah ikatan berbeda; pahami gugus fungsinya.','Hasil negatif juga informasi ilmiah; jangan mengubah data agar cocok dengan teori.','SDS yang tepat mengikuti produk, konsentrasi, dan produsen.']
HORROR=[('Botol tanpa label ditemukan di meja praktikum. Apa tindakan terbaik?',['Gunakan karena tampak jernih','Laporkan dan jangan gunakan sampai teridentifikasi','Cium untuk mengenali bahan'],1,'Bahan tidak dikenal dapat menimbulkan paparan atau reaksi yang tidak diperkirakan. Identifikasi melalui instruktur dan sistem pelabelan.'),('Pelarut mudah terbakar berada dekat sumber api. Apa tindakan terbaik?',['Lanjut bekerja','Nyalakan api untuk menguji pelarut','Hentikan pekerjaan dan beri tahu instruktur'],2,'Uap pelarut dapat tersulut. Ikuti prosedur laboratorium untuk mengendalikan sumber penyalaan.'),('Tumpahan bahan tidak dikenal terjadi. Apa yang kamu lakukan?',['Laporkan, jauhkan orang dari area, ikuti prosedur tumpahan','Campur dengan bahan lain untuk menetralkan','Bersihkan tanpa APD'],0,'Penanganan bergantung identitas bahan, SDS, APD dan prosedur darurat.')]
MYSTERIES=[('Larutan protein membentuk kompleks ungu dengan ion Cu²⁺ dalam suasana basa.',['Biuret','ELISA','Salkowski'],0,'Biuret mendeteksi ikatan peptida melalui pembentukan kompleks tembaga.'),('Asam askorbat mereduksi pewarna; titik akhir memberi warna merah jambu.',['Kjeldahl','DCPIP','Elektroforesis'],1,'DCPIP digunakan pada titrasi redoks vitamin C.'),('Kasein mengendap di sekitar pH 4,6. Fenomena utama?',['Titik isoelektrik','Oksidasi lipid','Penyabunan'],0,'Kelarutan kasein berkurang di dekat titik isoelektriknya.'),('Laktosa dipecah menjadi glukosa dan galaktosa. Enzimnya?',['Amilase','Laktase','Lipase'],1,'Laktase menghidrolisis ikatan glikosidik laktosa.')]

def challenge(items,key):
    index=st.selectbox('Pilih skenario',list(range(len(items))),format_func=lambda i:f'Skenario {i+1:02d}',key=key+'_idx');q,opts,answer,explanation=items[index];st.subheader(q);choice=st.radio('Jawaban',list(range(len(opts))),format_func=lambda i:opts[i],index=None,key=f'{key}_choice_{index}')
    if st.button('Periksa',key=f'{key}_check_{index}',type='primary'):
        if choice is None:st.warning('Pilih jawaban dahulu.')
        else:S.fun_done.add((key,index));(st.success if choice==answer else st.error)('Tepat!' if choice==answer else 'Belum tepat. Jawaban: '+opts[answer]);st.info(explanation)


def fun():
    hero('Discover the fun side of chemistry','Enam aktivitas singkat untuk memperkuat konsep dan budaya keselamatan.','06 / FUN LAB ZONE')
    feature=st.radio('Pilih aktivitas',['ChemBuddy','Lab Horror Story','Molecule Talks','Lab Achievement','Chemistry Fortune','Mystery Lab'],horizontal=True,key='fun_feature')
    if feature=='ChemBuddy':
        a,b=st.columns([1,2])
        with a:
            st.markdown('''<svg viewBox="0 0 180 180" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="5" y="5" width="170" height="170" rx="36" fill="#e1f3f0"/><path d="M65 30h50m-42 0v85a17 17 0 0 0 34 0V30" stroke="#102A43" stroke-width="5" fill="white" stroke-linecap="round"/><path d="M76 78h28v36a14 14 0 0 1-28 0z" fill="#14a59b"/><circle cx="83" cy="91" r="3" fill="#102A43"/><circle cx="97" cy="91" r="3" fill="#102A43"/><path d="M84 101q6 6 12 0" fill="none" stroke="#102A43" stroke-width="2.5" stroke-linecap="round"/><circle cx="128" cy="55" r="7" fill="#7dd3c7"/><circle cx="52" cy="64" r="5" fill="#7dd3c7"/></svg>''',unsafe_allow_html=True)
        with b:
            st.subheader('Halo, aku ChemBuddy!');topic=st.selectbox('Apa yang ingin kamu lakukan?',['Belajar materi','Persiapan praktikum','Hitung hasil','Keselamatan','Latihan kuis']);mapping={'Belajar materi':('Learn','Pilih bab dan tandai modul setelah dipahami.'),'Persiapan praktikum':('Practice','Periksa checklist alat dan bahan sebelum bekerja.'),'Hitung hasil':('Calculate','Pastikan satuan dan faktor pengenceran benar.'),'Keselamatan':('Safety','Cari informasi bahan dan periksa SDS produk.'),'Latihan kuis':('Evaluate','Kerjakan kuis dan pelajari pembahasannya.')};page,msg=mapping[topic];st.info(msg);st.button('Buka '+page,key='buddy_go',on_click=navigate,args=(page,));st.caption('Respons terprogram, bukan chatbot AI.')
    elif feature=='Lab Horror Story':challenge(HORROR,'horror')
    elif feature=='Molecule Talks':
        for index in range(0,len(MOLECULES),3):
            for c,(name,(tag,desc)) in zip(st.columns(3),list(MOLECULES.items())[index:index+3]):
                with c.container(border=True):st.markdown('<span class="module-tag">'+html.escape(tag)+'</span>',unsafe_allow_html=True);st.subheader(name);st.write(desc)
    elif feature=='Lab Achievement':
        badges=[('First Explorer',bool(S.visited),'Pelajari satu modul.'),('Safety Guardian',bool(S.safety_seen),'Baca informasi satu bahan.'),('Quiz Master',any(x['Skor (%)']>=80 for x in S.quiz_history),'Raih skor kuis ≥ 80%.'),('Calculation Expert',len(S.computed)>=3,'Gunakan tiga kalkulator berbeda.'),('Lab Champion',bool(S.completed) and bool(S.quiz_history) and bool(S.visited),'Selesaikan checklist, kuis, dan satu modul.')]
        for name,done,desc in badges:
            with st.container(border=True):st.markdown(('**Terbuka** — ' if done else '**Terkunci** — ')+name);st.caption(desc)
        st.progress(sum(x[1] for x in badges)/len(badges));st.caption('Lencana disimpan selama sesi, tanpa login atau database.')
    elif feature=='Chemistry Fortune':
        if st.button('Ambil fakta baru',type='primary'):S.fortune=random.choice([x for x in FORTUNES if x!=S.fortune]);S.fun_done.add(('fortune',0))
        st.info(S.fortune)
    else:challenge(MYSTERIES,'mystery')


def about():
    hero('About ChemBio Guide','Media pendamping pembelajaran dan praktikum Kimia Bioorganik.','07 / ABOUT')
    a,b=st.columns(2)
    with a.container(border=True):
        st.subheader('Identitas akademik');st.write('Politeknik AKA Bogor · D-IV Nanoteknologi Pangan');st.write('Tim pengembang: Iki, Safira, Sheryl, Salma, Elsa.');st.caption('Aplikasi versi pengembangan 2.0. Tidak mengklaim sebagai aplikasi resmi institusi.')
    with b.container(border=True):
        st.subheader('Sumber & batas penggunaan');bullets(['Blueprint Pengembangan ChemBio Guide (dokumen kelompok).','Materi dari arsip kode Safira, dengan sumber yang dicantumkan di data.py: Penuntun Praktik Bioorganik (2022), laporan praktikum, dan arsip kuis.','Kunci latihan dan kalkulator merupakan pengembangan baru dan perlu pemeriksaan dosen.'])
    st.warning('Diktat dan laporan asli tidak tersedia dalam unggahan saat ini. Materi, prosedur, nomor bab dan data SDS belum disahkan. Aplikasi tidak menggantikan SOP, instruktur, atau SDS resmi.')
    st.markdown('### Panduan penggunaan');bullets(['Learn: baca teori dan tandai modul selesai.','Practice: checklist, prosedur, observasi dan ekspor.','Calculate: masukkan parameter dan klik Hitung.','Safety: cari bahan dan periksa SDS aktual.','Evaluate: pilih cakupan kuis, kirim jawaban, pelajari umpan balik.','Fun Lab Zone: jelajahi enam aktivitas.'])
    st.caption('Data aktivitas hanya berada pada sesi aktif, tidak dikirim ke basis data eksternal.')

with st.sidebar:
    st.markdown('<div class="brand">ChemBio<span style="color:#5ed7c3">.</span> Guide<br><small>Bioorganic learning platform</small></div>',unsafe_allow_html=True)
    st.markdown('---');st.radio('Navigasi utama',PAGES,key='nav',label_visibility='collapsed');st.markdown('---');st.caption('POLITEKNIK AKA BOGOR');st.caption(f'{len(S.visited)}/30 modul dipelajari');st.progress(len(S.visited)/30);st.caption('v2.0 • Academic prototype')

{'Dashboard':home,'Learn':learn,'Practice':practice,'Calculate':calculate,'Safety':safety,'Evaluate':evaluate,'Fun Lab Zone':fun,'About':about}[S.nav]()
