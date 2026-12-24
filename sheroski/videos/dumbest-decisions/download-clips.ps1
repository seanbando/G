# Sheroski - The NBA's Dumbest Decisions Ever: download every YouTube clip (full list)
# Open PowerShell in an empty folder, then paste this whole file (or run: powershell -ExecutionPolicy Bypass -File .\download-clips.ps1).
# Grabs the highest real resolution, skips YouTube's AI-upscaled -sr versions, and puts the height in each name (look for 1080p).
# Then upload the folder to the Drive folder "Shotlist - The NBA's Dumbest Decisions Ever".
# These links came from search results, not a watched check. If a file is a reaction channel, has a watermark, or is under 1080p when better exists, tell me and I'll find another.
# Get by hand (not on YouTube as video): the screenshots and stat pages in shotlist-to-find.md, and a Jontay + Michael Porter Jr. photo (P07-B).
# CLIP 2 (Ty Lue "He thought we were up one") is only confirmed in print. P05-D is his full Game 1 postgame; if the line isn't on it, tell me and I'll rewrite that spot.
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

# ---- Batch two ----

# Ty Lue (CLIP 2)
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P05-D Ty Lue full postgame 2018 G1 CLIP2 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=tkwRplonV-w'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P05-D2 Ty Lue postgame G1 backup %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=evr4IMkwaKk'

# Schroder
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P03-A Schroder Lakers 2020-21 best of %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=HYIyhE1G2GM'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P03-B Schroder Celtics 38 pts %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=faXUcuGKzyo'

# Ja
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P04-A Ja best dunk 2022-23 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=KIyWtcFXkzI'

# Simmons
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P06-E Simmons drafted No 1 2016 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=71bMpnWjTa4'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P06-G Kings confirm Simmons Achilles %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=rYi92i2-Nbg'

# Gambling
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P07-A Jontay Porter Raptors early season %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=BsWRckkwf3I'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P07-D Porter lifetime ban news %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=wFXtYieiZDE'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P08-A Beasley Bucks 30 pts 8 threes %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=CHlqTRS_H9M'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P08-C Beasley and Ed Davis charged news %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=-jexA9eGWbY'

# Draft nights
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P09-B 2003 draft full first round %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=Ya0fTAzfE9M'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P09-C Pistons 2004 Finals G5 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=L24K-wN2vvg'

# Brooklyn
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P11-D Celtics draft Jaylen Brown 2016 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=-qT0NDuFlSY'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P11-E Celtics draft Tatum 2017 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=I01YfkkeLms'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P12-B Harden 76ers debut %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=9A-Tzk3bMmo'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P12-C Kyrie on KD trade Mavs presser %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=I0SpOETNP_0'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P12-C2 Durant Suns debut %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=D0wYcQf43Y4'

# Kawhi and SGA
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P13-C Kawhi PG Clippers intro 2019 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=ifYQW2W_Hmw'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P14-B SGA Clippers debut 2018 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=-cskbKf4Uos'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P15-C Kawhi Raptors home opener 2026 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=ViBi-n7aJ2g'

# Dallas payoffs
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P17-A Davis Wizards debut double-double %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=h6JWBYQdDAY'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P17-B Mavs fire Harrison news %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=IbKFEFBgYYQ'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P18-A Brunson Mavs 41 pts vs Jazz 2022 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=eg33LJFV0dE'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P20-A Brunson 45 pts Game 5 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=KKyB55NfqNg'

# ---- Batch three ----
# MPJ and Jontay on Curious Mike (MPJ's podcast), about Dec 2026. Long episode; I'll find the right seconds.
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P07-E MPJ and Jontay Curious Mike interview %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=_bzjCIgNyZg'
# Missing from the first run
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P18-A Brunson Mavs 41 pts vs Jazz 2022 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=eg33LJFV0dE'
yt-dlp -f $fmt -S $sort --merge-output-format mp4 -o 'P20-A Brunson 45 pts Game 5 %(height)sp.%(ext)s' 'https://www.youtube.com/watch?v=KKyB55NfqNg'
