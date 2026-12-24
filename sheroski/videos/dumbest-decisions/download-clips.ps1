# Sheroski - The NBA's Dumbest Decisions Ever: download the YouTube clips (first batch)
# Open PowerShell in an empty folder, then paste this whole file (or run: powershell -ExecutionPolicy Bypass -File .\download-clips.ps1).
# Grabs the highest real resolution, skips YouTube's AI-upscaled -sr versions, and puts the height in each name (look for 1080p).
# Then upload the folder to the Drive folder "Shotlist - The NBA's Dumbest Decisions Ever".
# These links came from search results, not a watched check. If a file is a reaction channel, has a watermark, or is under 1080p when better exists, tell me and I'll find another.
# Not in this batch (still looking): P05-D Ty Lue "He thought we were up one", Schroder, Ja, Porter, Beasley, Simmons Kings/Achilles, Davis Wizards, Brunson Mavs.
$fmt = 'bv*[format_id!*=-sr]+ba/b[format_id!*=-sr]'
$sort = 'res,vcodec:h264,ext:mp4:m4a'

# Hook
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P01-A Luka game-winner over Gobert 2024 WCF G2 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=FPedMKKQc9k'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P01-A2 Luka game-winner all angles %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=fqSTGIgHabI'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P01-D Mavs press conference Luka-AD trade FULL %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=rkWit7YgzqQ'

# JR Smith (CLIP 1)
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P05-A JR full sequence to OT 2018 G1 CLIP1 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=qmDsgGKHBEo'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P05-E JR I thought we were up %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=Ls8QaxhKTVs'

# Ben Simmons (CLIP 3)
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P06-A Simmons passes up dunk G7 Hawks %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=UHT6d0dApNA'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P06-C Doc Rivers on Simmons CLIP3 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=nDnx558IIqg'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P06-C2 Doc Rivers championship PG backup %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=e66yVkBZQl4'

# Darko (CLIP 4)
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P09-A Pistons draft Darko CLIP4 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=6DdxvErDzrc'

# Jokic (title, not the 41st-pick moment)
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P10-C Nuggets 2023 title Jokic FMVP %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=KESg1OXRyfU'

# Brooklyn
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P11-A KG Pierce Terry Nets intro 2013 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=HZOvvV-AvYw'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P12-A Nets big three 2021 moments %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=62CMiXAfuSk'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P12-A2 Nets Cavs 2OT 2021 all three %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=MIrdqWrNXGQ'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P12-D Celtics 2024 trophy presentation %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=EriYs5THFCo'

# Kawhi and SGA
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P13-A Raptors win 2019 title %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=YkX4lRWpvhg'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P13-A2 Kawhi 2019 Finals MVP %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=4-Ra2AJNrPQ'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P14-C OKC 2025 G7 final minutes uncut %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=vokice5FqkI'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P14-C2 OKC trophy SGA FMVP %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=CIpJjoM_ZS0'

# 2026 Finals (CLIP 5, 6, 7)
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P19-A Anunoby block and tip-in G4 CLIP5 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=99iXiozBCTU'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P19-A2 Anunoby 33 pts G4 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=fidYFFiCRfE'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P19-B Fox postgame G4 layup CLIP6 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=pFvzEDLyQoI'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P20-B Brunson FMVP 45 pts CLIP7 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=ITwzTEeiVeA'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P20-B2 Knicks full trophy presentation %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=dV8Q3mcy8lE'
