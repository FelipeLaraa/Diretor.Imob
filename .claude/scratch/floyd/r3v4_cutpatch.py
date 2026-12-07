import glob
d = glob.glob("/mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/scratch/floyd")[0]
s = open(d + "/r3v2_cut_v3.bak", encoding="utf-8").read()
a = s.index('f.append(f"[0:v]trim=start_frame=0:end_frame={N1}')
b = s.index('f.append(f"[0:v]trim=start_frame={START4}')
new = '''F0, F1 = 101, 125   # flash do decorado (sala TV+janela) em 3.36-4.16
f.append(f"[0:v]trim=start_frame=0:end_frame={F0},setpts=PTS-STARTPTS,setsar=1,fps=30[v1a]")
f.append(f"[1:v]trim=9.0:9.8,setpts=PTS-STARTPTS,setsar=1,fps=30,trim=end_frame={F1-F0},setpts=PTS-STARTPTS[v1f]")
f.append(f"[0:v]trim=start_frame={F1}:end_frame={N1},setpts=PTS-STARTPTS,setsar=1,fps=30[v1b]")
f.append("[v1a][v1f][v1b]concat=n=3:v=1:a=0[v1]")
# tour limpo: porta (0-2.0) / sala (15.2-17.1) / cozinha+lavanderia (11.0-13.2) / quarto (7.2-8.9)
f.append("[1:v]trim=0.0:2.0,setpts=PTS-STARTPTS,setsar=1,fps=30[d1]")
f.append("[1:v]trim=15.2:17.1,setpts=PTS-STARTPTS,setsar=1,fps=30[d2]")
f.append("[1:v]trim=11.0:13.2,setpts=PTS-STARTPTS,setsar=1,fps=30[d3]")
f.append("[1:v]trim=7.2:8.9,setpts=PTS-STARTPTS,setsar=1,fps=30[d4]")
f.append(f"[d1][d2][d3][d4]concat=n=4:v=1:a=0,fps=30,trim=end_frame={N2},setpts=PTS-STARTPTS[v2]")
'''
s = s[:a] + new + s[b:]
open(d + "/r3v2_cut.py", "w", encoding="utf-8").write(s)
