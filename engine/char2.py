"""Character rig v2: DukaanDidi-style (big rounded heads, thin outlines, lidded almond eyes,
detailed clothes, expressive hands). Upper-body framing by default (waist up), plus a back view
for over-the-shoulder shots.

Canvas: 800 x 1000, head centre ~ (400, 300), waist at y=900. Scale freely when compositing.
"""
import io, math
from functools import lru_cache
import cairosvg
from PIL import Image

OL = "#3B2A22"; SW = 3.2

def _q(v, step=1.0): return round(v / step) * step

# --------------------------------------------------------------------- people
PEOPLE = {
    # name: skin, hair style, hair col, top colour, top trim, extras
    "rohit": dict(skin="#C98652", hair="spiky", hcol="#2A1E1A", top="#6C8FD6", trim="#4A6CB8", kind="shirt", strap=True),
    "kabir": dict(skin="#B47447", hair="side", hcol="#231916", top="#3E7A72", trim="#2E5E58", kind="kurta", beard=True, vest="#D2A85C"),
    "aunty": dict(skin="#D08C5C", hair="bun", hcol="#2A1E1A", top="#B5477A", trim="#E9B44C", kind="saree", bindi=True, earrings=True, necklace=True, body=1.15),
    "pappu": dict(skin="#C07A4C", hair="short", hcol="#241A17", top="#E07B45", trim="#B85A2C", kind="kurta", mustache=True, body=1.12),
    "munna": dict(skin="#CF9462", hair="side", hcol="#2A1E1A", top="#4FA39A", trim="#3A827A", kind="shirt", apron=True),
    "sharma": dict(skin="#C68A5E", hair="bald", hcol="#BDB6AE", top="#F1ECE2", trim="#C9A979", kind="sweater", glasses=True, mustache=True, grey=True),
    "neha": dict(skin="#D29A6A", hair="pony", hcol="#2A1E1A", top="#8E7CC3", trim="#6E5BA8", kind="kurti", earrings=True, bindi=True),
    "sunita": dict(skin="#CB8A58", hair="bun", hcol="#2A1E1A", top="#D9774B", trim="#E9B44C", kind="saree", bindi=True, earrings=True, necklace=True, apron=False, body=1.1),
    "pinky": dict(skin="#D49A68", hair="pony", hcol="#241A17", top="#7FB8B0", trim="#4E8F87", kind="kurti", earrings=True, glasses=True),
    "cust4": dict(skin="#B47447", hair="short", hcol="#241A17", top="#8E7CC3", trim="#6E5BA8", kind="shirt", mustache=True),
    "lalit": dict(skin="#B9784A", hair="short", hcol="#241A17", top="#E9B44C", trim="#C99530", kind="kurta", mustache=True, vest="#7A4A2E", body=1.12),
    "bittu": dict(skin="#C98652", hair="spiky", hcol="#231916", top="#4FA39A", trim="#3A827A", kind="shirt"),
    "gupta": dict(skin="#C68A5E", hair="bald", hcol="#9E968E", top="#F1ECE2", trim="#C9A979", kind="kurta", mustache=True, grey=True, vest="#8E2F5C", body=1.15),
    "cust5": dict(skin="#D08C5C", hair="bun", hcol="#2A1E1A", top="#7EA6D8", trim="#E9B44C", kind="saree", bindi=True, earrings=True, body=1.1),
    "simran": dict(skin="#D49A68", hair="long", hcol="#3A2418", top="#E59AA8", trim="#C2185B", kind="kurti", earrings=True, glasses=False),
    "anjali": dict(skin="#B9784A", hair="bun", hcol="#241A17", top="#3E7A72", trim="#E9B44C", kind="kurti", earrings=True, bindi=True, necklace=True),
    "aman": dict(skin="#C98652", hair="spiky", hcol="#2A1E1A", top="#E07B45", trim="#B85A2C", kind="shirt", apron=True),
    "sahil": dict(skin="#B47447", hair="short", hcol="#231916", top="#5B7FD8", trim="#3F5FB0", kind="shirt", beard=True),
    "zoya": dict(skin="#D29A6A", hair="pony", hcol="#2A1E1A", top="#8DB27C", trim="#5E8A4E", kind="kurti", earrings=True, apron=True),
    "meher": dict(skin="#C68A5E", hair="bun", hcol="#3A2418", top="#7E78C8", trim="#5A54A8", kind="kurti", glasses=True, earrings=True),
    "cust6": dict(skin="#CF9462", hair="short", hcol="#241A17", top="#D9774B", trim="#B85A2C", kind="sweater"),
    "cust7": dict(skin="#C98E66", hair="pony", hcol="#2A1E1A", top="#3E7A72", trim="#E9B44C", kind="kurti", earrings=True),
    "chhotu": dict(skin="#B9784A", hair="spiky", hcol="#241A17", top="#E9B44C", trim="#C99530", kind="shirt", apron=True),
    "cust1": dict(skin="#B9784A", hair="short", hcol="#241A17", top="#D9774B", trim="#B85A2C", kind="shirt"),
    "cust2": dict(skin="#D49B6B", hair="bun", hcol="#2A1E1A", top="#7FB8B0", trim="#5E9A92", kind="kurti", earrings=True),
    "cust3": dict(skin="#A8683F", hair="side", hcol="#231916", top="#E9B44C", trim="#C99530", kind="shirt"),
    # ep08 doctor clinic
    "vidhi": dict(skin="#D29A6A", hair="long", hcol="#2A1E1A", top="#7FB8B0", trim="#4E8F87", kind="kurti", earrings=True, coat=True, stetho=True),
    "bansi": dict(skin="#C08055", hair="bald", hcol="#CFCAC4", top="#E9DCC4", trim="#B9A27E", kind="kurta", mustache=True, grey=True, glasses=True, shawl="#8E6B8E", body=1.05),
    "papa": dict(skin="#C68A5E", hair="side", hcol="#BDB6AE", top="#F1ECE2", trim="#C9A979", kind="kurta", mustache=True, grey=True, vest="#5E7A9A"),
    "mareez1": dict(skin="#CF9462", hair="bun", hcol="#2A1E1A", top="#E59AA8", trim="#C2185B", kind="saree", bindi=True, earrings=True),
    "mareez2": dict(skin="#B47447", hair="spiky", hcol="#241A17", top="#8DB27C", trim="#5E8A4E", kind="shirt"),
    # ep09 chai tapri
    "raju": dict(skin="#B47447", hair="short", hcol="#241A17", top="#F1E6D0", trim="#D9774B", kind="kurta", mustache=True, vest="#3E7A72"),
    "bunty": dict(skin="#C98652", hair="spiky", hcol="#2A1E1A", top="#E07B45", trim="#B85A2C", kind="shirt"),
    "kavya": dict(skin="#D29A6A", hair="pony", hcol="#2A1E1A", top="#F2B48E", trim="#D9774B", kind="kurti", earrings=True, apron=True),
    "riya": dict(skin="#C98652", hair="long", hcol="#241A17", top="#7FB8B0", trim="#3E7A72", kind="kurti", earrings=True, bindi=True),
    "dulhan": dict(skin="#D49B6B", hair="bun", hcol="#2A1E1A", top="#C8323A", trim="#E9B44C", kind="saree", bindi=True, earrings=True, necklace=True),
    "mohan": dict(skin="#B47447", hair="side", hcol="#BDB6AE", top="#EFE7D6", trim="#8E7CC3", kind="kurta", mustache=True, glasses=True, grey=True, vest="#6B4A7A", body=1.08),
    "pari": dict(skin="#D49A68", hair="pony", hcol="#241A17", top="#FF8FB1", trim="#D9577E", kind="kurti", earrings=False),
    "parimaa": dict(skin="#C98652", hair="bun", hcol="#241A17", top="#3E86B8", trim="#E9B44C", kind="saree", bindi=True, earrings=True),
    "deepak": dict(skin="#C68A5E", hair="short", hcol="#241A17", top="#F7F7F2", trim="#2E8B57", kind="shirt", glasses=False, apron=False, vest="#2E8B57"),
    "rawat": dict(skin="#B9784A", hair="bald", hcol="#E8E4DE", top="#D9C7A6", trim="#A88A5E", kind="sweater", glasses=True, mustache=True, grey=True),
    "pota": dict(skin="#B9784A", hair="spiky", hcol="#241A17", top="#E07B45", trim="#B85A2C", kind="shirt"),
    "rani": dict(skin="#C08055", hair="bun", hcol="#2A1E1A", top="#5E7FA8", trim="#3E5E86", kind="saree", earrings=True, body=1.02),
    "ranipati": dict(skin="#B47447", hair="short", hcol="#241A17", top="#F1E6D0", trim="#B98556", kind="kurta", mustache=True, vest="#7A4A2E"),
    "gurnam": dict(skin="#C68A5E", hair="turban", turban="#E9862E", hcol="#3A302C", top="#6F8FB0", trim="#4E6E90", kind="kurta", beard=True, body=1.12),
    "gurnamputt": dict(skin="#C98652", hair="turban", turban="#2E6FB5", hcol="#2A1E1A", top="#E9E2D6", trim="#B9A27E", kind="shirt", beard=False),
    "ranibeti": dict(skin="#C98652", hair="pony", hcol="#241A17", top="#E59AA8", trim="#B5477A", kind="kurti", earrings=True),
    "lata": dict(skin="#C98652", hair="bun", hcol="#2A1E1A", top="#A07AB8", trim="#E9B44C", kind="saree", earrings=True, shawl="#C9775A"),
    "pihu": dict(skin="#D49A68", hair="pony", hcol="#241A17", top="#F2B48E", trim="#D9774B", kind="kurti"),
    "jaggi": dict(skin="#B9784A", hair="short", hcol="#241A17", top="#C9B07A", trim="#9E8550", kind="shirt", mustache=True, body=1.1),
    "driver2": dict(skin="#A8683F", hair="side", hcol="#231916", top="#C9B07A", trim="#9E8550", kind="shirt", beard=True),
    "driver3": dict(skin="#C98E66", hair="spiky", hcol="#2A1E1A", top="#C9B07A", trim="#9E8550", kind="shirt"),
    "manager": dict(skin="#C68A5E", hair="side", hcol="#3A2A22", top="#7EA6D8", trim="#5A84B8", kind="shirt", glasses=True, mustache=True, body=1.12),
    # Ep16 AC repair, Nagpur + Ep17 bakery, Bhopal (owner rules: all new looks; no Muslim names/looks)
    "e16_vinod": dict(skin="#9C6440", hair="flat", hcol="#2A1E1A", top="#F28C28", trim="#3E3A44", kind="polo", strap=True, body=1.05),
    "e16_bhatia": dict(skin="#E3B48E", hair="bob", hcol="#C9C2BA", top="#8E7CC3", trim="#5E4E9A", kind="saree", glasses=True, bindi=True, earrings=True),
    "e16_neigh1": dict(skin="#C68A5E", hair="braid", hcol="#3A2418", top="#E25D5D", trim="#FFD54A", kind="jacket"),
    "e16_neigh2": dict(skin="#B47447", hair="receding", hcol="#8A8078", top="#3E7A5E", trim="#CFE6D2", kind="checkshirt", mustache=True, glasses=True, body=1.1),
    "e17_rekha": dict(skin="#D49A68", hair="wavy", hcol="#3A2418", top="#FBF7EF", trim="#E9A23B", kind="chef", bindi=True),
    "e17_chintu": dict(skin="#C98652", hair="mushroom", hcol="#1E1614", top="#F2C14E", trim="#2E6FB5", kind="tshirt", glasses=True),
    "e17_maa": dict(skin="#B9784A", hair="long", hcol="#241A17", top="#2E8B57", trim="#F2C14E", kind="saree", bindi=True),
    "e17_cust1": dict(skin="#E0AE86", hair="spiky", hcol="#4A3A34", top="#3E4A5E", trim="#9FB8D8", kind="checkshirt", body=1.1),
    "e17_cust2": dict(skin="#A86B42", hair="cap", hcol="#C8323A", top="#F4F1EA", trim="#3E86B8", kind="polo"),
    # Ep18 freelance video editor, Indore (all new looks: messy/lowbun/topknot/flatcap hair, hoodie/dupatta outfits, headphones, nose ring)
    "e18_arjun": dict(skin="#B07A52", hair="messy", hcol="#2B1D18", top="#6B7F3A", trim="#E8D9B0", kind="hoodie", headphones=True),
    "e18_shobha": dict(skin="#C78B5E", hair="lowbun", hcol="#8F8780", top="#D8452E", trim="#F2B632", kind="dupatta", bindi=True, nosering=True, body=1.12),
    "e18_cust1": dict(skin="#E2B08A", hair="topknot", hcol="#5A2E22", top="#F4E04D", trim="#2E7D6B", kind="kurti", earrings=True, glasses=True),
    "e18_cust2": dict(skin="#9A6142", hair="flatcap", hcol="#D9D4CC", top="#7A2E3A", trim="#D9B48A", kind="sweater", mustache=True, grey=True, body=1.08),
    "e19_rakesh": dict(skin="#B9825A", hair="slick", hcol="#1B1512", top="#7A1F2B", trim="#E9B44C", kind="shirt", mustache=True, vest="#2B2B30", body=1.08),
    "e19_nikhil": dict(skin="#D29D74", hair="undercut", hcol="#3A2A20", top="#BFD7EA", trim="#7A2E3A", kind="tie"),
    "e19_joshi": dict(skin="#C8916A", hair="receding", hcol="#E8E4DE", top="#7B5A3A", trim="#F4EBD8", kind="nehru", glasses=True, grey=True, body=1.04),
    "e19_off1": dict(skin="#B37750", hair="bob", hcol="#1E1614", top="#E8A0B4", trim="#5A3E8A", kind="tie", earrings=True),
    "e19_off2": dict(skin="#8E5B3C", hair="curly", hcol="#2A211C", top="#C98A1B", trim="#5A3E2B", kind="sweater", glasses=True),
    "e19_cust": dict(skin="#A86E48", hair="cap", hcol="#1F5E8C", top="#E9A23B", trim="#5A3E2B", kind="hoodie", mustache=True),
    "e20_manoj": dict(skin="#B37A52", hair="buzz", hcol="#2A2420", top="#5E7A8C", trim="#2B2B30", kind="shirt", apron=True, mustache=True, glasses=True, body=1.08),
    "e20_sharma": dict(skin="#D3A07A", hair="side", hcol="#D8D2CA", top="#C9B48A", trim="#8A7A5A", kind="safari", glasses=True, grey=True, body=1.12),
    "e21_kamla": dict(skin="#B9825A", hair="gajra", hcol="#2A1A14", top="#7A1F5E", trim="#E9B44C", kind="saree", bindi=True, earrings=True, glasses=True, necklace=True, body=1.1),
    "e21_nisha": dict(skin="#D29D74", hair="bangs", hcol="#3A2418", top="#2FA39A", trim="#F49AC1", kind="dupatta", earrings=True),
    "e21_maa": dict(skin="#C08A62", hair="shortcurl", hcol="#6E6A66", top="#2E8B9A", trim="#F2C14E", kind="cardigan", glasses=True, bindi=True),
    "e22_pema": dict(skin="#E0B48C", hair="beanie", hcol="#C8323A", top="#2E5E8C", trim="#F2C14E", kind="puffer", earrings=True),
    "e22_ankit": dict(skin="#C68A5E", hair="pompadour", hcol="#2A211C", top="#E9A23B", trim="#2B2B30", kind="hoodie", headphones=False, glasses=True),
    "e22_friend1": dict(skin="#A86E48", hair="bob", hcol="#1E1614", top="#8E7CC3", trim="#FFFFFF", kind="puffer"),
    "e22_friend2": dict(skin="#D3A07A", hair="buzz", hcol="#5A3E2B", top="#2E6FB5", trim="#3E3A44", kind="tshirt"),
    "e23_nitin": dict(skin="#C99068", hair="spiky", hcol="#2A1E1A", top="#1F7A6E", trim="#E9A23B", kind="polo", apron=True, beard=True),
    "e23_kapoor": dict(skin="#E2B996", hair="shortcurl", hcol="#B8B0A8", top="#C2185B", trim="#F7F3EC", kind="cardigan", glasses=True, necklace=True, body=1.08),
    "e24_suresh": dict(skin="#9C6440", hair="oiled", hcol="#1B1512", top="#B89A62", trim="#FFFFFF", kind="khaki", mustache=True),
    "e24_gudiya": dict(skin="#A87048", hair="twinbraids", hcol="#1E1614", top="#2E4A8C", trim="#C8323A", kind="schooluniform"),
    "e24_clerk": dict(skin="#C68A5E", hair="lowbun", hcol="#4A3A30", top="#6E8C5E", trim="#F7F3EC", kind="cardigan", glasses=True),
    # Ep25–34 (19 Dec batch, all new looks, charcheck gate)
    "e25_mahesh": dict(skin='#A86E48', hair='receding', hcol='#2A1F1A', top='#B8860B', trim='#FFFFFF', kind='kurta', mustache=True, vest=True, apron=True),
    "e25_sinha": dict(skin='#D9A57E', hair='lowbun', hcol='#5A4A44', top='#3E8E5A', trim='#E9B44C', kind='saree', bindi=True, glasses=True, necklace=True, body=1.08),
    "e25_chhotu": dict(skin='#8E5A38', hair='messy', hcol='#1A1210', top='#7AC943', trim='#FFFFFF', kind='tshirt'),
    "e26_shyam": dict(skin='#B07A50', hair='greyside', hcol='#CFC8C0', top='#E9862E', trim='#C8323A', kind='chef', mustache=True, body=1.12),
    "e26_golu": dict(skin='#A66E46', hair='spiky', hcol='#1A1210', top='#1D1D1F', trim='#2B2B2E', kind='hoodie', headphones=True, glasses=True),
    "e26_papa": dict(skin='#C9906A', hair='side', hcol='#2A1F1A', top='#556B2F', trim='#FFFFFF', kind='checkshirt'),
    "e26_beti": dict(skin='#C68A5E', hair='twinbraids', hcol='#2A1A14', top='#2EB7B0', trim='#FFFFFF', kind='kurti', earrings=True, shawl=True),
    "e27_vijay": dict(skin='#B27650', hair='messy', hcol='#151110', top='#2E7DA8', trim='#FFFFFF', kind='checkshirt', mustache=True, strap=True),
    "e27_patil": dict(skin='#8E5A3A', hair='shortcurl', hcol='#E8E4DC', top='#F4F0E6', trim='#8E5F3C', kind='nehru', glasses=True, mustache=True),
    "e28_ravi": dict(skin='#C08A62', hair='undercut', hcol='#3A2418', top='#1D1D1F', trim='#C9A227', kind='polo', mustache=True),
    "e28_mintu": dict(skin='#9A6440', hair='curly', hcol='#120E0C', top='#E9B44C', trim='#2B2B2E', kind='tshirt', apron=True),
    "e28_sunny": dict(skin='#D3A07A', hair='short', hcol='#2A1F1A', top='#A23B72', trim='#C8323A', kind='nehru', mustache=True, glasses=True),
    "e29_gurpreet": dict(skin='#9A6440', hair='turban', turban='#7A1F5E', hcol='#5A4A44', top='#CD5C5C', trim='#FFFFFF', kind='jacket', beard=True, body=1.15),
    "e29_papa": dict(skin='#E0B08A', hair='side', hcol='#3A2A20', top='#F2E6CF', trim='#FFFFFF', kind='sweater', glasses=True),
    "e29_bachchi": dict(skin='#D9A57E', hair='bangs', hcol='#2A1A14', top='#FFD54A', trim='#2E6FB5', kind='hoodie'),
    "e30_joseph": dict(skin='#7E4E30', hair='flatcap', hcol='#9E9890', top='#2E8B57', trim='#FFFFFF', kind='shirt', mustache=True, apron=True),
    "e30_annie": dict(skin='#8E5A3A', hair='braid', hcol='#120E0C', top='#FFD54A', trim='#FFFFFF', kind='schooluniform'),
    "e31_subrata": dict(skin='#B9825A', hair='curly', hcol='#2A1F1A', top='#8C1C3A', trim='#E9B44C', kind='kurta', glasses=True, mustache=True),
    "e31_bablu": dict(skin='#7E4E30', hair='buzz', hcol='#120E0C', top='#2E8B57', trim='#FFFFFF', kind='tshirt', apron=True, mustache=True),
    "e31_grahak": dict(skin='#D3A07A', hair='topknot', hcol='#2A1A14', top='#5E3E8C', trim='#FFFFFF', kind='kurti', necklace=True, earrings=True),
    "e32_meera": dict(skin='#B07A50', hair='bun', hcol='#1A1210', top='#FFD54A', trim='#FFFFFF', kind='dupatta', bindi=True),
    "e32_kamini": dict(skin='#D9A57E', hair='long', hcol='#3A2418', top='#2EB7B0', trim='#FFFFFF', kind='tshirt', earrings=True, glasses=True),
    "e32_maalik": dict(skin='#A86E48', hair='receding', hcol='#9E9890', top='#B5513E', trim='#FFFFFF', kind='safari', mustache=True, body=1.15),
    "e33_dinesh": dict(skin='#A86E48', hair='receding', hcol='#BDB7AC', top='#4A6FA5', trim='#FFFFFF', kind='cardigan', glasses=True, mustache=True, apron=True),
    "e33_rahul": dict(skin='#B9825A', hair='mushroom', hcol='#1A1210', top='#2EB7B0', trim='#FFFFFF', kind='jacket'),
    "e33_bachcha": dict(skin='#C68A5E', hair='short', hcol='#1A1210', top='#5E3E8C', trim='#FFFFFF', kind='schooluniform', shawl=True),
    "e33_maa": dict(skin='#D3A07A', hair='pony', hcol='#2A1A14', top='#F2E6CF', trim='#E9B44C', kind='dupatta', nosering=True, glasses=True),
    "e34_prakash": dict(skin='#8E5A38', hair='oiled', hcol='#151110', top='#F4F0E6', trim='#2E6FB5', kind='shirt', apron=True),
    "e34_lakshmi": dict(skin='#9A6440', hair='braid', hcol='#151110', top='#1F7A6E', trim='#E9B44C', kind='saree', bindi=True, earrings=True, necklace=True),
    "e34_kiran": dict(skin='#9A6440', hair='spiky', hcol='#151110', top='#B8860B', trim='#FFFFFF', kind='tshirt'),
    # Ep15 hardware shop (all new looks, charcheck gate)
    "e15_harish": dict(skin="#C68A5E", hair="puff", hcol="#1E1614", top="#2E3F66", trim="#9FB8D8", kind="checkshirt", glasses=True, body=1.1),
    "e15_aarav": dict(skin="#C9905E", hair="curly", hcol="#1E1512", top="#BFD9F2", trim="#C8323A", kind="uniform"),
    "e15_sonu": dict(skin="#8E5A36", hair="cap", hcol="#E0803E", top="#2E8B57", trim="#FFD54A", kind="tshirt"),
    "e15_doctor": dict(skin="#D8A27A", hair="curly", hcol="#4A3A34", top="#7E4A6E", trim="#C9A0C0", kind="kurti", coat=True, stetho=True, glasses=True),
    "e15_cust1": dict(skin="#7E4E30", hair="turban", turban="#6E3B6E", hcol="#2A1E1A", top="#3E4A5E", trim="#C9CED3", kind="jacket", body=1.1),
    "e15_cust2": dict(skin="#E0AE86", hair="curly", hcol="#6A3E2A", top="#9C5FB5", trim="#F2C14E", kind="tshirt", earrings=True),
    "e15_kid2": dict(skin="#B47447", hair="pony", hcol="#241A17", top="#E25D5D", trim="#FFFFFF", kind="tshirt"),
    # Ep14 noodles rehdi, Mussoorie
    "kishan": dict(skin="#B9784A", hair="side", hcol="#231916", top="#C8323A", trim="#8E1F28", kind="sweater", apron=True, mustache=True),
    "tanya": dict(skin="#D49A68", hair="long", hcol="#2A1E1A", top="#E9B44C", trim="#B9862C", kind="shirt", earrings=True),
    "dost1": dict(skin="#C98652", hair="spiky", hcol="#241A17", top="#5B7FD8", trim="#3F5FB0", kind="sweater"),
    "dost2": dict(skin="#D29A6A", hair="pony", hcol="#241A17", top="#E59AA8", trim="#C2185B", kind="kurti", earrings=True, glasses=True),
    "dost3": dict(skin="#B47447", hair="short", hcol="#231916", top="#8DB27C", trim="#5E8A4E", kind="shirt", beard=True),
}

def _dark(h, k=0.82):
    h = h.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % (int(r * k), int(g * k), int(b * k))

# --------------------------------------------------------------------- face parts
def eyes(lid=0.15, look=0.0, mood="neutral", blink=False, glasses=False):
    s = ""
    for cx in (342, 458):
        cy = 312
        if blink or lid >= 0.95:
            s += f'<path d="M{cx-26},{cy} Q{cx},{cy+9} {cx+26},{cy}" stroke="{OL}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            continue
        if mood == "happy_closed":
            s += f'<path d="M{cx-24},{cy+4} Q{cx},{cy-16} {cx+24},{cy+4}" stroke="{OL}" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
            continue
        # almond white (big, DukaanDidi-like)
        A, T, B = 34, 32, 26
        s += (f'<path d="M{cx-A},{cy} Q{cx},{cy-T} {cx+A},{cy} Q{cx},{cy+B} {cx-A},{cy} Z" fill="#FFFDF8" stroke="{OL}" stroke-width="{SW}"/>'
              f'<clipPath id="e{cx}"><path d="M{cx-A},{cy} Q{cx},{cy-T} {cx+A},{cy} Q{cx},{cy+B} {cx-A},{cy} Z"/></clipPath>'
              f'<g clip-path="url(#e{cx})"><circle cx="{cx+look}" cy="{cy+1}" r="17" fill="#3A2418"/><circle cx="{cx+look}" cy="{cy+1}" r="8" fill="#120B08"/>'
              f'<circle cx="{cx+look+5}" cy="{cy-5}" r="4.5" fill="#FFFFFF"/>')
        if lid > 0:
            yl = cy - T + 2 * T * lid
            s += f'<rect x="{cx-40}" y="{cy-40}" width="80" height="{max(0, yl-(cy-40))}" fill="SKIN"/>'
        s += '</g>'
        yl = cy - T / 2 + T * lid
        s += f'<path d="M{cx-A-2},{cy+1} Q{cx},{yl-14 if lid < 0.3 else yl-4} {cx+A+2},{cy+1}" stroke="{OL}" stroke-width="5" fill="none" stroke-linecap="round"/>'
        s += f'<path d="M{cx+A-2},{cy-3} l10,-8" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>' if cx > 400 else f'<path d="M{cx-A+2},{cy-3} l-10,-8" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>'
    if glasses:
        s += (f'<rect x="306" y="286" width="72" height="54" rx="22" fill="none" stroke="#3A2D25" stroke-width="5"/>'
              f'<rect x="422" y="286" width="72" height="54" rx="22" fill="none" stroke="#3A2D25" stroke-width="5"/>'
              f'<path d="M378,308 Q400,298 422,308" stroke="#3A2D25" stroke-width="5" fill="none"/>')
    return s

BROWS = {"neutral": ((318, 272, 342, 264, 366, 270), (434, 270, 458, 264, 482, 272)),
         "happy": ((318, 270, 342, 258, 366, 266), (434, 266, 458, 258, 482, 270)),
         "sad": ((318, 270, 342, 268, 366, 258), (434, 258, 458, 268, 482, 270)),
         "angry": ((318, 260, 342, 266, 366, 276), (434, 276, 458, 266, 482, 260)),
         "up": ((318, 258, 342, 246, 366, 254), (434, 254, 458, 246, 482, 258)),
         "flat": ((318, 270, 342, 268, 366, 270), (434, 270, 458, 268, 482, 270))}
def brows(kind, col):
    s = ""
    for (a, b, c, d, e, f) in BROWS[kind]:
        s += f'<path d="M{a},{b} Q{c},{d} {e},{f}" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return s

def mouth(kind):
    m = {
        "smile": '<path d="M378,384 Q400,400 422,384" stroke="#5A2A22" stroke-width="5" fill="none" stroke-linecap="round"/>',
        "grin": '<path d="M370,378 Q400,416 430,378 Z" fill="#7A2E2A" stroke="#5A2A22" stroke-width="4"/><path d="M376,380 Q400,390 424,380 L422,386 Q400,394 378,386 Z" fill="#FFFFFF"/>',
        "flat": '<path d="M382,390 L418,390" stroke="#5A2A22" stroke-width="5" stroke-linecap="round"/>',
        "sad": '<path d="M380,396 Q400,382 420,396" stroke="#5A2A22" stroke-width="5" fill="none" stroke-linecap="round"/>',
        "o": '<ellipse cx="400" cy="390" rx="12" ry="15" fill="#7A2E2A" stroke="#5A2A22" stroke-width="4"/>',
        "smirk": '<path d="M384,390 Q404,396 422,382" stroke="#5A2A22" stroke-width="5" fill="none" stroke-linecap="round"/>',
        "talk1": '<path d="M380,382 Q400,402 420,382 Z" fill="#7A2E2A" stroke="#5A2A22" stroke-width="4"/>',
        "talk2": '<ellipse cx="400" cy="390" rx="19" ry="14" fill="#7A2E2A" stroke="#5A2A22" stroke-width="4"/><path d="M386,398 Q400,404 414,398" fill="#E8706A"/>',
        "talk3": '<path d="M376,380 Q400,414 424,380 Z" fill="#7A2E2A" stroke="#5A2A22" stroke-width="4"/><path d="M384,382 L416,382 L414,388 L386,388 Z" fill="#FFFFFF"/>',
    }
    return m.get(kind, m["smile"])

def _hl(col, k=1.35):
    h = col.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % (min(255, int(r * k + 28)), min(255, int(g * k + 22)), min(255, int(b * k + 18)))

def hair_behind(style, col):
    """Hair mass drawn BEHIND the head (gives volume, long hair, bun, ponytail)."""
    dk = _dark(col, 0.8)
    if style == "bun":
        return (f'<path d="M262,330 Q246,170 400,150 Q554,170 538,330 Q540,380 520,400 L280,400 Q260,380 262,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<circle cx="400" cy="132" r="62" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M352,120 Q400,96 448,120 M346,146 Q400,124 454,146" stroke="{dk}" stroke-width="4" fill="none"/>'
                f'<path d="M370,100 Q400,86 428,98" stroke="{_hl(col)}" stroke-width="6" fill="none" opacity="0.5" stroke-linecap="round"/>')
    if style == "pony":
        return (f'<path d="M262,330 Q246,170 400,152 Q554,170 538,330 Q540,380 520,400 L280,400 Q260,380 262,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M500,220 Q600,250 588,400 Q580,500 540,570 Q556,470 538,400 Q528,330 496,290 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M548,300 Q572,380 556,480" stroke="{dk}" stroke-width="4" fill="none"/>'
                f'<rect x="498" y="232" width="34" height="22" rx="8" fill="#C8323A" stroke="{OL}" stroke-width="2.5" transform="rotate(35 515 243)"/>')
    if style == "long":
        return (f'<path d="M258,330 Q240,166 400,150 Q560,166 542,330 Q556,470 566,580 Q500,600 470,560 L330,560 Q300,600 234,580 Q244,470 258,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M270,400 Q262,480 256,560 M530,400 Q538,480 544,560" stroke="{dk}" stroke-width="4" fill="none"/>')
    if style == "curly":
        return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>' for x, y, r in
                       ((290, 300, 52), (510, 300, 52), (300, 220, 60), (500, 220, 60), (360, 170, 64), (440, 170, 64), (400, 150, 60)))
    if style == "braid":   # side braid falling over the right shoulder
        out = f'<path d="M262,330 Q246,170 400,152 Q554,170 538,330 Q540,380 520,400 L280,400 Q260,380 262,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
        for k in range(6):
            y = 380 + k * 46; x = 520 + 10 * math.sin(k)
            out += f'<ellipse cx="{x:.0f}" cy="{y}" rx="{30-k*2}" ry="28" fill="{col}" stroke="{OL}" stroke-width="{SW}"/><path d="M{x-18:.0f},{y-6} Q{x:.0f},{y+10} {x+18:.0f},{y-6}" stroke="{dk}" stroke-width="3" fill="none"/>'
        return out + f'<rect x="504" y="652" width="32" height="18" rx="6" fill="#E25D5D" stroke="{OL}" stroke-width="2.5"/>'
    if style == "wavy":    # shoulder-length waves
        return (f'<path d="M256,330 Q238,166 400,150 Q562,166 544,330 Q566,380 548,420 Q574,460 548,500 Q520,520 500,500 L300,500 Q280,520 252,500 Q226,460 252,420 Q234,380 256,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M266,400 Q248,430 268,460 M534,400 Q552,430 532,460" stroke="{dk}" stroke-width="4" fill="none"/>')
    if style == "bob":     # chin-length bob
        return (f'<path d="M256,330 Q240,166 400,150 Q560,166 544,330 Q548,420 530,452 Q500,470 486,440 L314,440 Q300,470 270,452 Q252,420 256,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if style == "lowbun":  # centre-parted hair pulled into a low bun at the nape (peeks out on the right)
        return (f'<path d="M262,330 Q246,170 400,152 Q554,170 538,330 Q540,380 520,400 L280,400 Q260,380 262,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<circle cx="540" cy="404" r="44" fill="{col}" stroke="{OL}" stroke-width="{SW}"/><path d="M512,390 Q540,372 566,396" stroke="{dk}" stroke-width="4" fill="none"/>')
    if style == "topknot":  # hair pulled up into a knot on top of the head
        return (f'<path d="M266,320 Q252,176 400,162 Q548,176 534,320 Q520,250 400,240 Q280,250 266,320 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<ellipse cx="400" cy="140" rx="50" ry="40" fill="{col}" stroke="{OL}" stroke-width="{SW}"/><path d="M366,132 Q400,112 434,132" stroke="{dk}" stroke-width="4" fill="none"/>'
                f'<rect x="372" y="168" width="56" height="14" rx="6" fill="#F2B632" stroke="{OL}" stroke-width="2.5"/>')
    if style == "gajra":   # smooth bun at the nape with a white jasmine string around it
        out = (f'<path d="M262,330 Q246,170 400,152 Q554,170 538,330 Q540,380 520,400 L280,400 Q260,380 262,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
               f'<circle cx="534" cy="392" r="48" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>')
        for k in range(9):
            a = -1.2 + k * 0.33
            out += f'<circle cx="{534+56*math.cos(a):.0f}" cy="{392+56*math.sin(a):.0f}" r="11" fill="#FFFFFF" stroke="{OL}" stroke-width="2"/>'
        return out
    if style == "bangs":   # straight fringe, hair to the shoulders
        return (f'<path d="M256,330 Q240,166 400,150 Q560,166 544,330 Q552,440 540,500 L260,500 Q248,440 256,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if style == "twinbraids":  # two braids, one each side, with ribbons
        out = f'<path d="M262,330 Q246,170 400,152 Q554,170 538,330 Q540,380 520,400 L280,400 Q260,380 262,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
        for side in (-1, 1):
            for k in range(5):
                y = 400 + k * 40; x = 400 + side * (138 + 6 * math.sin(k))
                out += f'<ellipse cx="{x:.0f}" cy="{y}" rx="{24-k*2}" ry="24" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
            out += f'<path d="M{400+side*138-22},612 l22,14 l22,-14 l-6,22 l-16,-6 l-16,6 Z" fill="#E25D5D" stroke="{OL}" stroke-width="2.5"/>'
        return out
    if style == "shortcurl":  # short permed curls, older lady
        return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>' for x, y, r in
                       ((282, 320, 40), (518, 320, 40), (290, 250, 44), (510, 250, 44), (340, 196, 46), (460, 196, 46), (400, 176, 48)))
    if style == "patka":
        return f'<ellipse cx="400" cy="250" rx="142" ry="118" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
    if style in ("buzz", "pompadour", "oiled", "beanie"):
        return f'<path d="M266,320 Q252,176 400,162 Q548,176 534,320 Q520,250 400,240 Q280,250 266,320 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
    if style in ("short", "side", "spiky", "greyside", "cap", "puff", "flat", "mushroom", "receding", "messy", "flatcap"):
        return f'<path d="M266,320 Q252,176 400,162 Q548,176 534,320 Q520,250 400,240 Q280,250 266,320 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
    return ""

def hair_front(style, col):
    """Fringe / hairline drawn OVER the head: parts, strands and a soft highlight so hair never reads as a flat cap."""
    dk, hl = _dark(col, 0.78), _hl(col)
    if style == "messy":   # tousled fringe falling unevenly over the forehead
        return (f'<path d="M270,318 Q258,190 340,166 Q400,148 470,168 Q542,194 530,318 Q522,270 504,250 L490,274 L470,238 L452,270 L430,234 L410,268 L390,232 L370,264 L350,236 L330,262 L310,244 Q282,262 270,318 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M330,200 Q360,186 380,214 M410,190 Q440,180 460,210 M470,200 Q500,206 506,232" stroke="{dk}" stroke-width="3.5" fill="none"/>'
                f'<path d="M352,180 Q400,166 448,178" stroke="{hl}" stroke-width="7" fill="none" opacity="0.45" stroke-linecap="round"/>'
                f'<path d="M282,298 L282,326 M518,298 L518,326" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    if style == "topknot":  # smooth pulled-back hairline, comb lines towards the knot
        return (f'<path d="M272,316 Q262,184 400,174 Q538,184 528,316 Q514,240 400,226 Q286,240 272,316 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M320,226 Q350,190 392,178 M480,226 Q450,190 408,178 M296,262 Q320,214 360,196" stroke="{dk}" stroke-width="3.5" fill="none"/>'
                f'<path d="M346,196 Q376,184 404,182" stroke="{hl}" stroke-width="7" fill="none" opacity="0.45" stroke-linecap="round"/>')
    if style == "flatcap":  # grey tweed flat cap with a short brim over short grey hair
        return (f'<path d="M272,320 Q268,262 290,240 L304,256 Q292,290 292,326 Z M528,320 Q532,262 510,240 L496,256 Q508,290 508,326 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M266,262 Q262,180 392,166 Q520,166 546,232 Q552,256 528,262 Q400,240 266,262 Z" fill="#7A6E62" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M300,262 Q430,236 552,258 Q566,282 530,286 Q420,266 300,282 Z" fill="#5E544A" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                + "".join(f'<path d="M{x},{186+abs(x-400)//8} l14,40" stroke="#94887B" stroke-width="3"/>' for x in range(300, 520, 28)))
    if style == "lowbun":  # centre parting, grey streak at the front
        return (f'<path d="M398,180 Q318,176 284,236 Q266,280 276,336 Q290,272 318,246 Q352,214 398,206 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M402,180 Q482,176 516,236 Q534,280 524,336 Q510,272 482,246 Q448,214 402,206 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M392,186 Q340,196 306,240" stroke="#E8E4DE" stroke-width="9" fill="none" opacity="0.85" stroke-linecap="round"/>'
                f'<path d="M512,250 Q472,212 414,198" stroke="{dk}" stroke-width="3.5" fill="none"/>')
    if style in ("bun", "pony", "long", "braid", "wavy", "bob"):
        # centre parting with two soft lobes sweeping to the temples
        return (f'<path d="M398,180 Q318,176 284,236 Q266,280 276,336 Q290,272 318,246 Q352,214 398,206 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M402,180 Q482,176 516,236 Q534,280 524,336 Q510,272 482,246 Q448,214 402,206 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M300,250 Q336,212 386,198 M512,250 Q472,212 414,198" stroke="{dk}" stroke-width="3.5" fill="none"/>'
                f'<path d="M330,206 Q356,192 384,188" stroke="{hl}" stroke-width="7" fill="none" opacity="0.45" stroke-linecap="round"/>')
    if style == "buzz":    # very short buzz cut: stubble shade + fine dots, grey temples
        out = f'<path d="M274,316 Q266,196 400,184 Q534,196 526,316 Q514,240 400,232 Q286,240 274,316 Z" fill="{col}" opacity="0.92" stroke="{OL}" stroke-width="3"/>'
        for k in range(26):
            out += f'<circle cx="{300+(k*37)%200+ (k%3)*12}" cy="{200+(k*23)%50}" r="3" fill="{dk}"/>'
        return out + f'<path d="M280,300 L280,324 M520,300 L520,324" stroke="#B8B2AA" stroke-width="10" stroke-linecap="round"/>'
    if style == "gajra":   # centre parting, smooth sides
        return (f'<path d="M270,330 Q258,190 400,174 Q542,190 530,330 Q522,250 470,232 Q430,220 400,226 Q370,220 330,232 Q278,250 270,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M400,176 V228" stroke="{dk}" stroke-width="4"/><path d="M400,230 V250" stroke="#C8323A" stroke-width="6" stroke-linecap="round"/>')
    if style == "bangs":   # straight-cut fringe across the forehead
        return (f'<path d="M268,330 Q256,184 400,170 Q544,184 532,330 L532,270 Q400,262 268,270 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M300,262 V236 M340,262 V228 M380,262 V226 M420,262 V226 M460,262 V228 M500,262 V236" stroke="{dk}" stroke-width="3.5"/>'
                f'<path d="M330,196 Q400,182 470,196" stroke="{hl}" stroke-width="7" fill="none" opacity="0.45" stroke-linecap="round"/>')
    if style == "twinbraids":
        return (f'<path d="M270,330 Q258,190 400,174 Q542,190 530,330 Q522,250 470,232 Q430,220 400,226 Q370,220 330,232 Q278,250 270,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M400,176 V228" stroke="{dk}" stroke-width="4"/>'
                f'<rect x="300" y="196" width="34" height="14" rx="6" fill="#F2C14E" stroke="{OL}" stroke-width="2.5" transform="rotate(-20 317 203)"/>')
    if style == "beanie":  # knitted woollen cap with a pom-pom and a folded rim (col = cap colour)
        out = (f'<path d="M262,300 Q256,150 400,140 Q544,150 538,300 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
               f'<rect x="254" y="268" width="292" height="50" rx="22" fill="{dk}" stroke="{OL}" stroke-width="{SW}"/>'
               f'<circle cx="400" cy="128" r="34" fill="#FBF7EE" stroke="{OL}" stroke-width="{SW}"/>')
        for x in range(280, 540, 22): out += f'<path d="M{x},274 V312" stroke="{OL}" stroke-width="2" opacity="0.35"/>'
        out += f'<path d="M300,226 Q400,206 500,226" stroke="#FBF7EE" stroke-width="10" fill="none" stroke-dasharray="14 10"/>'
        return f'<g transform="translate(0,-34)">{out}</g>'
    if style == "pompadour":  # tall swept-up quiff at the front, short sides
        return (f'<path d="M276,320 Q266,214 300,196 Q300,128 380,116 Q470,108 506,150 Q536,190 526,320 Q512,244 470,236 Q420,226 380,236 Q320,232 296,262 Q282,284 276,320 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M318,196 Q360,140 440,134 M340,214 Q392,160 480,166" stroke="{dk}" stroke-width="3.5" fill="none"/>'
                f'<path d="M350,146 Q410,124 470,138" stroke="{hl}" stroke-width="9" fill="none" opacity="0.5" stroke-linecap="round"/>')
    if style == "oiled":   # flat oiled hair, sharp side parting, glossy
        return (f'<path d="M272,318 Q262,200 330,184 Q420,170 512,196 Q534,226 528,312 Q518,246 470,238 Q410,226 330,234 L326,206 Q292,232 284,270 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M330,186 L328,232" stroke="#F4E8D8" stroke-width="4"/>'
                f'<path d="M360,196 Q430,186 500,206" stroke="{hl}" stroke-width="11" fill="none" opacity="0.6" stroke-linecap="round"/>')
    if style == "shortcurl":
        return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{OL}" stroke-width="3"/>' for x, y, r in
                       ((310, 230, 30), (350, 206, 30), (400, 198, 30), (450, 206, 30), (490, 230, 30)))
    if style == "patka":   # small sporty Sikh patka (col) knotted on top, no turban wraps
        return (f'<path d="M266,300 Q258,160 400,150 Q542,160 534,300 Q470,252 400,250 Q330,252 266,300 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<circle cx="400" cy="150" r="34" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M300,250 Q400,214 500,250" stroke="{dk}" stroke-width="4" fill="none"/>')
    if style == "spiky":
        return (f'<path d="M272,316 Q262,210 320,186 L318,146 L352,174 L374,132 L398,170 L428,134 L444,174 L478,150 L478,190 Q540,214 528,316 Q514,244 470,236 Q430,226 400,240 Q362,226 326,238 Q286,248 272,316 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M350,196 L362,174 M402,192 L410,166 M446,196 L460,176" stroke="{hl}" stroke-width="5" opacity="0.45" stroke-linecap="round"/>'
                f'<path d="M282,298 L282,326 M518,298 L518,326" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    if style == "side":
        # side parting at x~350, big sweep to the right
        return (f'<path d="M274,320 Q262,196 350,178 Q450,164 512,206 Q534,236 530,312 Q514,250 474,232 Q418,210 352,226 Q356,196 350,188 Q300,206 290,250 Q282,280 274,320 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M352,190 Q420,182 490,214 M360,206 Q430,200 500,236" stroke="{dk}" stroke-width="3.5" fill="none"/>'
                f'<path d="M380,186 Q430,180 470,194" stroke="{hl}" stroke-width="7" fill="none" opacity="0.45" stroke-linecap="round"/>'
                f'<path d="M282,298 L282,326 M518,298 L518,326" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    if style == "short":
        return (f'<path d="M272,316 Q262,190 400,176 Q538,190 528,316 Q520,250 496,234 Q470,222 444,232 Q420,216 396,230 Q370,216 344,232 Q316,222 300,236 Q280,252 272,316 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M320,214 l10,-10 M352,204 l10,-12 M388,200 l8,-12 M424,202 l8,-12 M460,208 l8,-10" stroke="{dk}" stroke-width="3.5" stroke-linecap="round"/>'
                f'<path d="M350,192 Q400,182 450,192" stroke="{hl}" stroke-width="7" fill="none" opacity="0.45" stroke-linecap="round"/>'
                f'<path d="M282,298 L282,326 M518,298 L518,326" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    if style == "turban":
        # pagri: peaked dome over the forehead with diagonal wraps
        return (f'<path d="M262,300 Q250,190 330,150 Q400,118 470,150 Q550,190 538,300 Q520,262 470,250 Q430,244 400,262 Q370,244 330,250 Q280,262 262,300 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M400,262 L392,140" stroke="{dk}" stroke-width="4" fill="none"/>'
                f'<path d="M282,256 Q330,196 400,182 M296,226 Q350,170 420,160 M518,256 Q470,200 404,190" stroke="{dk}" stroke-width="4" fill="none"/>'
                f'<path d="M330,168 Q370,150 410,148" stroke="{hl}" stroke-width="8" fill="none" opacity="0.45" stroke-linecap="round"/>')
    if style == "curly":
        dk, hl = _dark(col, 0.72), _hl(col)
        out = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>' for x, y, r in
                      ((292, 262, 34), (330, 218, 38), (376, 198, 38), (424, 198, 38), (470, 218, 38), (508, 262, 34)))
        out += "".join(f'<path d="M{x-14},{y} q14,-14 28,0" stroke="{dk}" stroke-width="3.5" fill="none"/>' for x, y in ((330, 222), (376, 202), (424, 202), (470, 222)))
        return out + f'<path d="M360,190 Q390,178 420,184" stroke="{hl}" stroke-width="6" fill="none" opacity="0.45" stroke-linecap="round"/>'
    if style == "flat":    # flat-top crew cut, squared silhouette
        return (f'<path d="M276,312 L276,210 Q280,172 330,168 L470,168 Q520,172 524,210 L524,312 Q508,250 470,236 L330,236 Q292,250 276,312 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                + "".join(f'<path d="M{x},176 V226" stroke="{dk}" stroke-width="3"/>' for x in range(312, 500, 26)))
    if style == "mushroom":  # kid bowl cut with straight fringe
        return (f'<path d="M262,330 Q250,170 400,154 Q550,170 538,330 L520,330 Q512,276 492,262 L308,262 Q288,276 280,330 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                + "".join(f'<path d="M{x},212 L{x+6},262" stroke="{dk}" stroke-width="3"/>' for x in range(316, 490, 30))
                + f'<path d="M340,188 Q400,170 460,186" stroke="{hl}" stroke-width="8" fill="none" opacity="0.45" stroke-linecap="round"/>')
    if style == "receding":  # high forehead, hair at the sides and back only
        return (f'<path d="M270,320 Q262,250 290,214 Q300,230 304,262 Q296,290 292,322 Z M530,320 Q538,250 510,214 Q500,230 496,262 Q504,290 508,322 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M350,196 Q400,186 450,196" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round" opacity="0.7"/>')
    if style == "puff":
        # thick hair combed up and back into a big rounded puff (no parting)
        dk, hl = _dark(col, 0.75), _hl(col)
        return (f'<path d="M272,320 Q258,200 320,160 Q360,120 420,124 Q500,128 528,190 Q542,236 528,320 Q512,256 470,240 Q430,226 400,232 Q360,226 330,240 Q288,256 272,320 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M318,200 Q380,150 470,170 M330,226 Q400,186 500,210" stroke="{dk}" stroke-width="4" fill="none"/>'
                f'<path d="M350,160 Q400,140 450,150" stroke="{hl}" stroke-width="8" fill="none" opacity="0.45" stroke-linecap="round"/>'
                f'<path d="M282,298 L282,326 M518,298 L518,326" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    if style == "undercut":  # shaved sides (stubble shade), long top swept over to the left
        dk, hl = _dark(col, 0.72), _hl(col)
        return (f'<path d="M276,318 Q270,252 292,226 L304,236 Q292,272 292,320 Z M524,318 Q530,252 508,226 L496,236 Q508,272 508,320 Z" fill="{_hl(col)}" opacity="0.55"/>'
                f'<path d="M300,236 Q290,186 340,166 Q410,140 480,166 Q520,184 512,230 Q470,206 420,212 Q360,220 318,262 Q300,252 300,236 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M326,226 Q380,180 470,180 M352,240 Q410,200 494,204" stroke="{dk}" stroke-width="3.5" fill="none"/>'
                f'<path d="M352,176 Q400,160 452,168" stroke="{hl}" stroke-width="8" fill="none" opacity="0.5" stroke-linecap="round"/>')
    if style == "gandhicap":  # white boat-shaped Gandhi topi over short grey hair
        return (f'<path d="M278,312 Q272,270 290,250 L302,262 Q292,290 294,316 Z M522,312 Q528,270 510,250 L498,262 Q508,290 506,316 Z" fill="{col}" stroke="{OL}" stroke-width="2.5"/>'
                f'<path d="M282,250 Q280,196 400,184 Q520,196 518,250 Q400,232 282,250 Z" fill="#FBFAF5" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M290,244 Q400,226 510,244" stroke="#D9D4C8" stroke-width="6" fill="none"/><path d="M400,186 V236" stroke="#D9D4C8" stroke-width="4"/>')
    if style == "slick":   # combed straight back with volume and a glossy shine (no parting, no fringe)
        dk, hl = _dark(col, 0.72), _hl(col)
        return (f'<path d="M274,318 Q262,214 304,180 Q350,146 410,150 Q484,154 516,196 Q536,232 526,318 Q516,262 494,242 Q470,224 440,222 Q400,218 360,224 Q324,230 304,250 Q284,272 274,318 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M318,232 Q340,180 400,168 M352,226 Q376,180 440,172 M392,222 Q420,184 480,190 M436,222 Q470,200 506,216" stroke="{dk}" stroke-width="3.5" fill="none"/>'
                f'<path d="M336,196 Q380,164 446,166" stroke="{hl}" stroke-width="9" fill="none" opacity="0.55" stroke-linecap="round"/>'
                f'<path d="M282,298 L282,326 M518,298 L518,326" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    if style == "greyside":
        # neat side part with grey temples (40s shop owner)
        g = "#BDB6AE"
        return (f'<path d="M274,320 Q262,196 350,178 Q450,164 512,206 Q534,236 530,312 Q514,250 474,232 Q418,210 352,226 Q356,196 350,188 Q300,206 290,250 Q282,280 274,320 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M276,312 Q276,270 290,248 L300,262 Q290,290 290,320 Z M524,312 Q526,270 510,240 L500,256 Q512,290 512,320 Z" fill="{g}" stroke="{OL}" stroke-width="2"/>'
                f'<path d="M352,190 Q420,182 490,214" stroke="{_dark(col, 0.78)}" stroke-width="3.5" fill="none"/>')
    if style == "cap":
        # baseball cap (colour = hcol), peak to the front
        return (f'<path d="M270,300 Q258,170 400,158 Q542,170 530,300 Q470,250 400,252 Q330,250 270,300 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M300,262 Q400,236 520,268 Q560,280 570,300 Q470,272 300,282 Z" fill="{_dark(col, 0.8)}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<circle cx="400" cy="160" r="9" fill="{_dark(col, 0.7)}"/><path d="M340,200 Q400,180 460,200" stroke="#FFFFFF" stroke-width="6" fill="none" opacity="0.35"/>'
                f'<path d="M282,298 L282,326 M518,298 L518,326" stroke="#241A17" stroke-width="7" stroke-linecap="round"/>')
    if style == "bald":
        return (f'<path d="M272,350 Q262,270 290,240 L306,252 Q290,290 292,356 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M528,350 Q538,270 510,240 L494,252 Q510,290 508,356 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                f'<path d="M340,210 Q380,196 420,200" stroke="#FFFFFF" stroke-width="10" fill="none" opacity="0.25" stroke-linecap="round"/>')
    return ""

def hair_back(style, col):
    """Hair as seen from behind (over-the-shoulder shots)."""
    base = f'<ellipse cx="400" cy="300" rx="132" ry="140" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
    if style == "bun": base += f'<circle cx="400" cy="300" r="56" fill="{_dark(col, 0.85)}" stroke="{OL}" stroke-width="{SW}"/><path d="M380,250 Q400,240 420,250" stroke="#C8323A" stroke-width="6" fill="none"/>'
    if style == "pony": base += f'<path d="M370,380 Q400,520 430,380 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
    if style == "long": base = (f'<path d="M268,300 Q262,160 400,158 Q538,160 532,300 Q548,460 540,590 L260,590 Q252,460 268,300 Z" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                                f'<path d="M330,330 Q320,460 316,580 M400,320 Q404,460 400,585 M470,330 Q480,460 484,580" stroke="#000000" stroke-width="3" fill="none" opacity="0.25"/>')
    base += (f'<path d="M300,250 Q400,196 500,250" stroke="{_dark(col, 1.6) if False else "#FFFFFF"}" stroke-width="6" fill="none" opacity="0.18" stroke-linecap="round"/>'
             f'<path d="M330,330 Q360,400 350,430 M400,300 Q410,390 400,438 M470,330 Q440,400 450,430" stroke="#000000" stroke-width="3" fill="none" opacity="0.25"/>')
    if style == "turban": base = (f'<ellipse cx="400" cy="290" rx="138" ry="146" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
                                  f'<path d="M280,250 Q400,180 520,250 M276,300 Q400,226 524,300 M290,350 Q400,290 510,350" stroke="{_dark(col, 0.78)}" stroke-width="5" fill="none"/>')
    if style == "lowbun": base += f'<circle cx="400" cy="410" r="50" fill="{_dark(col, 0.85)}" stroke="{OL}" stroke-width="{SW}"/>'
    if style == "topknot": base += f'<ellipse cx="400" cy="150" rx="50" ry="40" fill="{col}" stroke="{OL}" stroke-width="{SW}"/>'
    if style == "flatcap": base += f'<path d="M266,262 Q262,170 400,160 Q538,170 534,262 Q400,236 266,262 Z" fill="#7A6E62" stroke="{OL}" stroke-width="{SW}"/>'
    if style == "bald": base = f'<ellipse cx="400" cy="300" rx="132" ry="140" fill="SKIN" stroke="{OL}" stroke-width="{SW}"/><path d="M270,320 Q300,420 400,430 Q500,420 530,320 Q500,380 400,388 Q300,380 270,320 Z" fill="{col}"/>'
    return base

# --------------------------------------------------------------------- arms / hands
def arm(side, target, skin, sleeve, trim, prop, body=1.0, long_sleeve=True):
    """Two-bone IK arm. side=-1 screen-left, +1 screen-right. target=(x,y) hand position in canvas coords.
    The elbow always bends outward/downward like a natural arm."""
    sx = 400 + side * 132 * body; sy = 548
    L1, L2 = 185, 170
    tx, ty = target
    dx, dy = tx - sx, ty - sy; d = max(20.0, min(L1 + L2 - 2, math.hypot(dx, dy)))
    base = math.atan2(dy, dx)
    off = math.acos(max(-1, min(1, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))))
    cands = [base + off, base - off]
    # elbow away from body centre (outward), and lower when possible
    def score(a):
        ex_, ey_ = sx + L1 * math.cos(a), sy + L1 * math.sin(a)
        return side * (ex_ - 400) * 0.6 + ey_ * 1.0
    a = max(cands, key=score)
    ex, ey = sx + L1 * math.cos(a), sy + L1 * math.sin(a)
    hx, hy = sx + dx / math.hypot(dx, dy) * d if math.hypot(dx, dy) > 0 else tx, 0
    # place hand exactly where reachable
    ang2 = math.atan2(ty - ey, tx - ex); hx, hy = ex + L2 * math.cos(ang2), ey + L2 * math.sin(ang2)
    w = 62
    fore_col = sleeve if long_sleeve else skin
    w2 = w - 10
    up = (f'<path d="M{sx},{sy} L{ex:.1f},{ey:.1f}" stroke="{OL}" stroke-width="{w+2*SW}" stroke-linecap="round"/>'
          f'<path d="M{ex:.1f},{ey:.1f} L{hx:.1f},{hy:.1f}" stroke="{OL}" stroke-width="{w2+2*SW}" stroke-linecap="round"/>')
    lo = (f'<path d="M{ex:.1f},{ey:.1f} L{hx:.1f},{hy:.1f}" stroke="{fore_col}" stroke-width="{w2}" stroke-linecap="round"/>'
          f'<path d="M{sx},{sy} L{ex:.1f},{ey:.1f}" stroke="{sleeve}" stroke-width="{w}" stroke-linecap="round"/>'
          f'<path d="M{ex + (sx - ex) * 0.12:.1f},{ey + (sy - ey) * 0.12:.1f} Q{ex:.1f},{ey:.1f} {ex + (hx - ex) * 0.12:.1f},{ey + (hy - ey) * 0.12:.1f}" stroke="{_dark(sleeve, 0.8)}" stroke-width="3" fill="none" opacity="0.6"/>')
    cuff = ""
    if long_sleeve:
        cx_ = ex + (hx - ex) * 0.8; cy_ = ey + (hy - ey) * 0.8
        ang = math.degrees(math.atan2(hy - ey, hx - ex))
        cuff = f'<g transform="translate({cx_:.1f},{cy_:.1f}) rotate({ang:.1f})"><rect x="-10" y="-30" width="20" height="60" rx="6" fill="{trim}" stroke="{OL}" stroke-width="2.5"/></g>'
    fa = math.degrees(math.atan2(hy - ey, hx - ex))
    hand = (f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({fa:.1f})">'
            f'<ellipse cx="{-6 * 0}" cy="{-side * 22}" rx="15" ry="10" transform="rotate({-side * 35} 0 {-side * 22})" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
            f'<path d="M-14,-24 Q14,-30 30,-14 Q38,0 30,14 Q14,30 -14,24 Z" fill="{skin}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<path d="M14,-12 Q24,-10 30,-6 M14,0 Q26,0 32,2 M14,12 Q24,12 29,10" stroke="{_dark(skin, 0.75)}" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
            f'</g>')
    p = PROPS.get(prop, "")
    if p: hand += f'<g transform="translate({hx:.1f},{hy:.1f})">{p}</g>'
    return up + lo + cuff + hand, (hx, hy)

PROPS = {
    "phone": '<rect x="-20" y="-70" width="40" height="72" rx="8" fill="#2B2B33" stroke="#3B2A22" stroke-width="3"/><rect x="-15" y="-64" width="30" height="58" rx="4" fill="#8FD3FF"/>',
    "camera": ('<rect x="-56" y="-46" width="112" height="72" rx="12" fill="#2E2E33" stroke="#3B2A22" stroke-width="3.5"/>'
               '<rect x="-40" y="-60" width="30" height="16" rx="3" fill="#2E2E33" stroke="#3B2A22" stroke-width="3"/>'
               '<circle cx="6" cy="-10" r="26" fill="#55595F" stroke="#3B2A22" stroke-width="3.5"/><circle cx="6" cy="-10" r="13" fill="#7FC4E8"/>'
               '<circle cx="42" cy="-30" r="5" fill="#D8423A"/>'),
    "pen": '<path d="M-6,-60 L6,-60 L6,10 L0,24 L-6,10 Z" fill="#3E6FD0" stroke="#3B2A22" stroke-width="3"/>',
    "cup": '<path d="M-26,-44 L26,-44 L20,10 L-20,10 Z" fill="#F4F1EA" stroke="#3B2A22" stroke-width="3"/><path d="M26,-30 Q46,-24 26,-6" stroke="#3B2A22" stroke-width="4" fill="none"/>',
    "plate": '<ellipse cx="0" cy="-12" rx="62" ry="16" fill="#D7DEE4" stroke="#3B2A22" stroke-width="3.5"/><path d="M-30,-18 L-8,-56 L14,-18 Z" fill="#E0A646" stroke="#3B2A22" stroke-width="3.5"/><path d="M2,-18 L24,-52 L44,-18 Z" fill="#D99A3A" stroke="#3B2A22" stroke-width="3.5"/>',
    "file": '<rect x="-44" y="-96" width="88" height="110" rx="6" fill="#F4F1EA" stroke="#3B2A22" stroke-width="3.5"/><path d="M-28,-70 H28 M-28,-48 H28 M-28,-26 H14" stroke="#9AA3A8" stroke-width="4"/>',
    "ladle": '<path d="M0,-90 L0,10" stroke="#8C949B" stroke-width="9" stroke-linecap="round"/><ellipse cx="0" cy="18" rx="22" ry="14" fill="#B9C0C6" stroke="#3B2A22" stroke-width="3"/>',
    "tiffin": '<rect x="-40" y="-92" width="80" height="30" rx="6" fill="#C9CED3" stroke="#3B2A22" stroke-width="3"/><rect x="-40" y="-60" width="80" height="30" rx="6" fill="#C9CED3" stroke="#3B2A22" stroke-width="3"/><rect x="-40" y="-28" width="80" height="30" rx="6" fill="#C9CED3" stroke="#3B2A22" stroke-width="3"/><path d="M-30,-92 Q0,-130 30,-92" stroke="#8C949B" stroke-width="6" fill="none"/>',
    "katli": '<ellipse cx="0" cy="-8" rx="46" ry="12" fill="#E8E2D8" stroke="#3B2A22" stroke-width="3"/><path d="M-22,-14 L-6,-30 L10,-14 L-6,2 Z" fill="#EFE3CF" stroke="#3B2A22" stroke-width="2.5"/><path d="M6,-14 L22,-30 L38,-14 L22,2 Z" fill="#EFE3CF" stroke="#3B2A22" stroke-width="2.5"/>',
    "khata": '<rect x="-50" y="-100" width="100" height="120" rx="6" fill="#C8323A" stroke="#3B2A22" stroke-width="3.5"/><rect x="-40" y="-92" width="80" height="104" rx="4" fill="#F7EFE0"/><path d="M-30,-70 H30 M-30,-50 H30 M-30,-30 H30 M-30,-10 H14" stroke="#9AA3A8" stroke-width="4"/>',
    "box": '<rect x="-56" y="-70" width="112" height="76" rx="8" fill="#E59AA8" stroke="#3B2A22" stroke-width="3.5"/><rect x="-8" y="-70" width="16" height="76" fill="#C8323A"/><path d="M-20,-78 Q0,-100 20,-78" stroke="#C8323A" stroke-width="6" fill="none"/>',
    "kurta": '<path d="M-34,-110 L34,-110 L44,-76 L32,-72 L36,40 L-36,40 L-32,-72 L-44,-76 Z" fill="#3E7A72" stroke="#3B2A22" stroke-width="3"/><path d="M-36,28 H36" stroke="#E9B44C" stroke-width="5"/><circle cx="0" cy="-30" r="12" fill="#3F6FD0" stroke="#3B2A22" stroke-width="2"/><path d="M0,-42 q10,-22 4,-30 M0,-42 q-10,-22 -4,-30 M0,-42 v-30" stroke="#2E8B57" stroke-width="3" fill="none"/>',
    "checklist": '<rect x="-48" y="-110" width="96" height="124" rx="6" fill="#FFFBF0" stroke="#3B2A22" stroke-width="3.5"/><rect x="-20" y="-118" width="40" height="16" rx="4" fill="#8C949B" stroke="#3B2A22" stroke-width="2"/><path d="M-34,-80 l6,6 l10,-12 M-34,-50 l6,6 l10,-12 M-34,-20 l6,6 l10,-12" stroke="#2E8B57" stroke-width="4" fill="none"/><path d="M-10,-78 H34 M-10,-48 H34 M-10,-18 H30" stroke="#9AA3A8" stroke-width="4"/>',
    "candle": '<rect x="-14" y="-70" width="28" height="74" rx="4" fill="#FBF3DE" stroke="#3B2A22" stroke-width="3"/><path d="M0,-70 V-80" stroke="#3B2A22" stroke-width="3"/><path d="M0,-80 Q-10,-96 0,-116 Q10,-96 0,-80 Z" fill="#FFC83D" stroke="#E07B2A" stroke-width="2"/>',
    "parchi": '<rect x="-40" y="-100" width="80" height="108" rx="4" fill="#FFFFFF" stroke="#3B2A22" stroke-width="3"/><text x="-30" y="-74" font-family="Baloo 2" font-weight="800" font-size="22" fill="#2E8B57">Rx</text><path d="M-28,-52 H28 M-28,-34 H28 M-28,-16 H16" stroke="#7EA6D8" stroke-width="4"/>',
    "kettle": '<path d="M-40,-60 Q-44,6 0,8 Q44,6 40,-60 Z" fill="#B9C0C6" stroke="#3B2A22" stroke-width="3.5"/><path d="M40,-46 L70,-72" stroke="#3B2A22" stroke-width="9" stroke-linecap="round"/><path d="M40,-46 L70,-72" stroke="#B9C0C6" stroke-width="4" stroke-linecap="round"/><ellipse cx="0" cy="-60" rx="40" ry="10" fill="#9EA6AD" stroke="#3B2A22" stroke-width="3"/><path d="M-26,-66 Q0,-110 26,-66" stroke="#3B2A22" stroke-width="6" fill="none"/>',
    "glass": '<path d="M-20,-50 L20,-50 L15,8 L-15,8 Z" fill="#F7EAD2" stroke="#3B2A22" stroke-width="3" opacity="0.95"/><path d="M-18,-34 L18,-34 L15,8 L-15,8 Z" fill="#C98E4C"/><path d="M-20,-50 L20,-50 L15,8 L-15,8 Z" fill="none" stroke="#3B2A22" stroke-width="3"/>',
    "money": '<rect x="-52" y="-40" width="104" height="56" rx="6" fill="#8FCB8A" stroke="#3B2A22" stroke-width="3"/><circle cx="0" cy="-12" r="14" fill="#6BAF66" stroke="#3B2A22" stroke-width="2"/>',
}

# --------------------------------------------------------------------- body
def torso(c, body):
    w = 150 * body
    top, trim = c["top"], c["trim"]
    s = (f'<path d="M{400-w},600 Q{400-w},520 {400-w+40},505 Q400,470 {400+w-40},505 Q{400+w},520 {400+w},600 '
         f'L{400+w+14},1000 L{400-w-14},1000 Z" fill="{top}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    kind = c["kind"]
    if kind == "saree":
        s += (f'<path d="M{400+w-30},505 Q{400+20},640 {400-w+10},760 L{400-w+10},840 Q{400+40},700 {400+w},560 Z" fill="{trim}" stroke="{OL}" stroke-width="{SW}"/>'
              f'<path d="M{400+w-30},505 Q{400+20},640 {400-w+10},760" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.6"/>')
        for k in range(6):
            s += f'<circle cx="{400-w+40+k*42}" cy="{770-k*48}" r="5" fill="#FFF3C8"/>'
    elif kind in ("kurta", "kurti"):
        s += (f'<path d="M400,470 L400,640" stroke="{OL}" stroke-width="3"/>'
              f'<path d="M370,478 L400,540 L430,478" fill="none" stroke="{trim}" stroke-width="10"/>')
        for y in (570, 610): s += f'<circle cx="400" cy="{y}" r="6" fill="{trim}" stroke="{OL}" stroke-width="2"/>'
    elif kind == "shirt":
        s += (f'<path d="M352,482 L400,530 L448,482 L432,470 L400,500 L368,470 Z" fill="{trim}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M400,530 V1000" stroke="{trim}" stroke-width="4"/>')
        for y in (580, 660, 740): s += f'<circle cx="412" cy="{y}" r="5" fill="#FFFFFF" stroke="{OL}" stroke-width="2"/>'
    elif kind == "chef":  # baker's double-breasted white coat with coloured neckband
        s += (f'<path d="M352,478 Q400,500 448,478 L448,500 Q400,520 352,500 Z" fill="{trim}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M430,520 L380,1000" stroke="{OL}" stroke-width="2.5"/>')
        for y in (580, 660, 740, 820):
            s += f'<circle cx="{372+(y-580)*0.06:.0f}" cy="{y}" r="7" fill="{trim}" stroke="{OL}" stroke-width="2"/><circle cx="{448-(y-580)*0.04:.0f}" cy="{y}" r="7" fill="{trim}" stroke="{OL}" stroke-width="2"/>'
        s += f'<rect x="{400-w+40}" y="640" width="60" height="10" rx="4" fill="{trim}"/>'
    elif kind == "polo":  # work polo: soft collar, 2-button placket, chest patch
        s += (f'<path d="M350,480 L400,512 L450,480 L440,504 L400,530 L360,504 Z" fill="{trim}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M400,530 V610" stroke="{OL}" stroke-width="2.5"/>'
              f'<circle cx="410" cy="552" r="5" fill="#FFFFFF" stroke="{OL}" stroke-width="2"/><circle cx="410" cy="586" r="5" fill="#FFFFFF" stroke="{OL}" stroke-width="2"/>'
              f'<rect x="{400+w-130}" y="600" width="70" height="44" rx="8" fill="{trim}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M{400+w-118},622 h46" stroke="#FFFFFF" stroke-width="5"/>')
    elif kind == "checkshirt":  # checked shirt: grid of thin lines + collar + buttons
        for k in range(-5, 6):
            s += f'<path d="M{400+k*30},505 V1000" stroke="{trim}" stroke-width="5" opacity="0.55"/>'
        for y in range(540, 1000, 34):
            s += f'<path d="M{400-w-10},{y} H{400+w+10}" stroke="{trim}" stroke-width="5" opacity="0.55"/>'
        s += (f'<path d="M352,482 L400,530 L448,482 L432,470 L400,500 L368,470 Z" fill="{top}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M400,530 V1000" stroke="{OL}" stroke-width="2.5"/>')
        for y in (580, 660, 740): s += f'<circle cx="412" cy="{y}" r="5" fill="#FFFFFF" stroke="{OL}" stroke-width="2"/>'
    elif kind == "hoodie":  # hood rolled behind the neck, drawstrings, kangaroo pocket
        s += (f'<path d="M318,506 Q330,456 372,452 Q400,500 428,452 Q470,456 482,506 Q400,560 318,506 Z" fill="{_dark(top, 0.85)}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M384,512 L376,640 M416,512 L424,640" stroke="{trim}" stroke-width="6" stroke-linecap="round"/>'
              f'<circle cx="376" cy="646" r="7" fill="{trim}" stroke="{OL}" stroke-width="2"/><circle cx="424" cy="646" r="7" fill="{trim}" stroke="{OL}" stroke-width="2"/>'
              f'<path d="M{400-w+50},800 L{400+w-50},800 L{400+w-20},920 L{400-w+20},920 Z" fill="{_dark(top, 0.9)}" stroke="{OL}" stroke-width="2.5"/>')
    elif kind == "dupatta":  # salwar kurta with a dupatta draped over both shoulders (trim colour, dotted border)
        s += (f'<path d="M370,478 L400,530 L430,478" fill="none" stroke="{_dark(top, 0.8)}" stroke-width="8"/>'
              f'<path d="M{400-w+6},530 Q400,700 {400+w-6},530" stroke="{OL}" stroke-width="46" fill="none"/>'
              f'<path d="M{400-w+6},530 Q400,700 {400+w-6},530" stroke="{trim}" stroke-width="40" fill="none"/>'
              f'<path d="M{400-w+6},530 Q400,700 {400+w-6},530" stroke="#FFFFFF" stroke-width="4" fill="none" stroke-dasharray="4 12" opacity="0.8"/>'
              f'<path d="M{400-w-8},540 L{400-w+60},540 L{400-w+56},1000 L{400-w-14},1000 Z" fill="{trim}" stroke="{OL}" stroke-width="{SW}"/>'
              f'<path d="M{400-w+40},560 V1000" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="4 12" opacity="0.8"/>')
    elif kind == "tshirt":
        s += (f'<path d="M356,482 Q400,520 444,482" fill="none" stroke="{trim}" stroke-width="12"/>'
              f'<path d="M{400-w+20},700 H{400+w-20}" stroke="{trim}" stroke-width="22" opacity="0.85"/>')
    elif kind == "uniform":
        s += (f'<path d="M352,482 L400,530 L448,482 L432,470 L400,500 L368,470 Z" fill="#FFFFFF" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M392,520 L408,520 L420,700 L400,730 L380,700 Z" fill="{trim}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M{400-w+30},640 h70 v44 h-70 Z" fill="none" stroke="{OL}" stroke-width="2.5"/>')
    elif kind == "jacket":
        s += (f'<path d="M372,486 L400,560 L428,486 L428,1000 L372,1000 Z" fill="{trim}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M386,560 V1000 M414,560 V1000" stroke="#C9CED3" stroke-width="4"/>'
              f'<rect x="{400-w+28}" y="760" width="60" height="70" rx="6" fill="none" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{400+w-88}" y="760" width="60" height="70" rx="6" fill="none" stroke="{OL}" stroke-width="2.5"/>')
    elif kind == "nehru":  # kurta (trim colour) under a sleeveless Nehru jacket (top colour), mandarin collar, pocket square
        s += (f'<path d="M372,486 L400,520 L428,486 L428,1000 L372,1000 Z" fill="{trim}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M370,472 Q400,486 430,472 L430,492 Q400,506 370,492 Z" fill="{_dark(top, 0.8)}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M{400-w+34},660 h64" stroke="{OL}" stroke-width="3"/><path d="M{400-w+44},660 l10,-22 l10,22 l10,-18 l8,18" fill="#F2C14E" stroke="{OL}" stroke-width="2"/>')
        for y in (560, 630, 700, 770, 840): s += f'<circle cx="376" cy="{y}" r="6" fill="#E9D7A8" stroke="{OL}" stroke-width="2"/>'
    elif kind == "tie":  # office shirt with a tie and an ID card on a lanyard
        s += (f'<path d="M352,482 L400,530 L448,482 L432,470 L400,500 L368,470 Z" fill="{top}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M390,506 L410,506 L404,526 L418,720 L400,748 L382,720 L396,526 Z" fill="{trim}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M360,490 L{400+w-60},690 M440,490 L{400+w-40},690" stroke="#C8323A" stroke-width="5"/>'
              f'<rect x="{400+w-86}" y="688" width="66" height="84" rx="8" fill="#FFFFFF" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{400+w-74}" y="700" width="42" height="30" rx="4" fill="#9FB8D8"/><path d="M{400+w-74},746 h42 M{400+w-74},758 h30" stroke="#8A8F96" stroke-width="4"/>')
    elif kind == "safari":  # beige safari suit: wide collar, 4 flap pockets, belt
        s += (f'<path d="M340,482 L400,540 L460,482 L446,468 L400,510 L354,468 Z" fill="{_dark(top, 0.88)}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M400,540 V1000" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{400-w+30}" y="600" width="70" height="66" rx="6" fill="none" stroke="{OL}" stroke-width="2.5"/><path d="M{400-w+30},620 h70" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{400+w-100}" y="600" width="70" height="66" rx="6" fill="none" stroke="{OL}" stroke-width="2.5"/><path d="M{400+w-100},620 h70" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{400-w-6}" y="860" width="{2*w+12}" height="26" fill="{_dark(top, 0.8)}" stroke="{OL}" stroke-width="2.5"/>')
    elif kind == "puffer":  # quilted winter puffer jacket with zip and high collar
        for y in range(560, 1000, 70): s += f'<path d="M{400-w-6},{y} Q400,{y+16} {400+w+6},{y}" stroke="{_dark(top, 0.78)}" stroke-width="5" fill="none"/>'
        s += (f'<path d="M344,476 Q400,452 456,476 L456,520 Q400,500 344,520 Z" fill="{_dark(top, 0.88)}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M400,500 V1000" stroke="{trim}" stroke-width="7"/><rect x="392" y="540" width="16" height="26" rx="4" fill="{trim}" stroke="{OL}" stroke-width="2"/>')
    elif kind == "cardigan":  # open cardigan (top) over a plain blouse (trim), big buttons
        s += (f'<path d="M366,482 L400,520 L434,482 L434,1000 L366,1000 Z" fill="{trim}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M366,482 L380,1000 M434,482 L420,1000" stroke="{OL}" stroke-width="2.5"/>')
        for y in (600, 700, 800): s += f'<circle cx="352" cy="{y}" r="11" fill="#E9D7A8" stroke="{OL}" stroke-width="2.5"/>'
        s += f'<path d="M{400-w},960 H366 M434,960 H{400+w}" stroke="{_dark(top, 0.8)}" stroke-width="16"/>'
    elif kind == "khaki":  # auto-driver khaki uniform: epaulettes, two chest pockets, name badge, pen
        s += (f'<path d="M352,482 L400,530 L448,482 L432,470 L400,500 L368,470 Z" fill="{_dark(top, 0.85)}" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M400,530 V1000" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{400-w+8}" y="512" width="70" height="18" rx="6" fill="{_dark(top, 0.8)}" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{400+w-78}" y="512" width="70" height="18" rx="6" fill="{_dark(top, 0.8)}" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{400-w+36}" y="600" width="66" height="70" rx="6" fill="none" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{400+w-102}" y="600" width="66" height="70" rx="6" fill="none" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{400+w-96}" y="570" width="54" height="22" rx="4" fill="{trim}" stroke="{OL}" stroke-width="2"/>'
              f'<path d="M{400-w+60},580 V630" stroke="#2E6FB5" stroke-width="7" stroke-linecap="round"/>')
    elif kind == "schooluniform":  # white shirt, tie (trim), pinafore straps (top)
        s += (f'<path d="M{400-w},505 L{400-w+40},505 L{400-w+60},1000 L{400-w-14},1000 Z" fill="#FBFBF7"/>'
              f'<path d="M{400+w},505 L{400+w-40},505 L{400+w-60},1000 L{400+w+14},1000 Z" fill="#FBFBF7"/>'
              f'<path d="M352,482 L400,530 L448,482 L432,470 L400,500 L368,470 Z" fill="#FBFBF7" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M392,520 L408,520 L416,640 L400,660 L384,640 Z" fill="{trim}" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{400-w+56}" y="700" width="{2*w-112}" height="300" fill="{top}" stroke="{OL}" stroke-width="2.5"/>')
    elif kind == "sweater":
        s += (f'<path d="M352,488 L400,600 L448,488" fill="#F7F3EC" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M{400-w},960 H{400+w}" stroke="{trim}" stroke-width="14"/>')
    if c.get("vest"):
        s += (f'<path d="M{400-w+10},540 Q{400-w+30},505 380,490 L388,1000 L{400-w-4},1000 Z" fill="{c["vest"]}" stroke="{OL}" stroke-width="{SW}"/>'
              f'<path d="M{400+w-10},540 Q{400+w-30},505 420,490 L412,1000 L{400+w+4},1000 Z" fill="{c["vest"]}" stroke="{OL}" stroke-width="{SW}"/>')
    if c.get("apron"):
        s += f'<path d="M330,640 L470,640 L486,1000 L314,1000 Z" fill="#FBF7EE" stroke="{OL}" stroke-width="{SW}"/><path d="M336,640 L360,500 M464,640 L440,500" stroke="#FBF7EE" stroke-width="10"/>'
    if c.get("strap"):
        s += (f'<path d="M{400-w+40},512 L{400+w-30},820" stroke="#2B2B2E" stroke-width="13" stroke-linecap="round"/>')
    if c.get("coat"):
        s += (f'<path d="M{400-w-4},560 Q{400-w+20},505 372,486 L392,640 L372,1000 L{400-w-16},1000 Z" fill="#FBFBF7" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
              f'<path d="M{400+w+4},560 Q{400+w-20},505 428,486 L408,640 L428,1000 L{400+w+16},1000 Z" fill="#FBFBF7" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
              f'<path d="M372,486 L346,560 L392,640 M428,486 L454,560 L408,640" fill="none" stroke="{OL}" stroke-width="2.5"/>'
              f'<rect x="{400+w-92}" y="700" width="66" height="70" rx="6" fill="#F1F1EA" stroke="{OL}" stroke-width="2.5"/>'
              f'<path d="M{400+w-78},690 V728" stroke="#3E6FD0" stroke-width="7" stroke-linecap="round"/>')
    if c.get("stetho"):
        s += ('<path d="M352,486 Q326,600 372,690 Q400,720 428,690 Q474,600 448,486" stroke="#3A3F48" stroke-width="9" fill="none" stroke-linecap="round"/>'
              '<path d="M400,712 V770" stroke="#3A3F48" stroke-width="8"/><circle cx="400" cy="786" r="20" fill="#B9C0C6" stroke="#3A3F48" stroke-width="6"/>')
    if c.get("shawl"):
        sh = c["shawl"]
        s += (f'<path d="M{400-w-6},600 Q{400-w},515 372,490 Q400,520 428,490 Q{400+w},515 {400+w+6},600 L{400+w-30},700 Q400,640 {400-w+30},700 Z" fill="{sh}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
              f'<path d="M{400-w+30},690 Q400,632 {400+w-30},690" stroke="#F4E3C8" stroke-width="5" fill="none" stroke-dasharray="10 8"/>')
    if c.get("headphones"):  # over-ear headphones resting around the neck
        s += (f'<path d="M318,498 Q400,560 482,498" stroke="#2B2B33" stroke-width="14" fill="none" stroke-linecap="round"/>'
              f'<ellipse cx="322" cy="500" rx="30" ry="36" fill="#2B2B33" stroke="{OL}" stroke-width="3"/><ellipse cx="322" cy="500" rx="16" ry="20" fill="#E25D5D"/>'
              f'<ellipse cx="478" cy="500" rx="30" ry="36" fill="#2B2B33" stroke="{OL}" stroke-width="3"/><ellipse cx="478" cy="500" rx="16" ry="20" fill="#E25D5D"/>')
    if c.get("necklace"):
        s += '<path d="M352,486 Q400,548 448,486" stroke="#E9B44C" stroke-width="7" fill="none"/><circle cx="400" cy="532" r="9" fill="#C8323A" stroke="#E9B44C" stroke-width="3"/>'
    return s

def head(c, lid, look, mood_brow, mouth_kind, blink, tilt, eye_mood="neutral"):
    skin = c["skin"]
    s = hair_behind(c["hair"], c.get("turban", c["hcol"]) if c["hair"] == "turban" else c["hcol"])
    s += (f'<path d="M372,420 L372,486 Q400,500 428,486 L428,420 Z" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
         f'<path d="M373,456 Q400,476 427,456 L427,470 Q400,488 373,470 Z" fill="{_dark(skin, 0.86)}"/>')
    # ears + earrings
    s += (f'<ellipse cx="268" cy="322" rx="20" ry="30" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
          f'<ellipse cx="532" cy="322" rx="20" ry="30" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>')
    if c.get("earrings"):
        s += '<circle cx="266" cy="360" r="10" fill="#E9B44C" stroke="#3B2A22" stroke-width="2.5"/><circle cx="534" cy="360" r="10" fill="#E9B44C" stroke="#3B2A22" stroke-width="2.5"/>'
    # head shape: big rounded
    s += f'<path d="M272,300 Q268,180 400,176 Q532,180 528,300 Q534,402 470,438 Q400,470 330,438 Q266,402 272,300 Z" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
    if c.get("beard"):
        s += f'<path d="M282,340 Q292,446 400,470 Q508,446 518,340 Q500,410 452,404 Q426,392 400,400 Q374,392 348,404 Q300,410 282,340 Z" fill="{c["hcol"]}" stroke="{OL}" stroke-width="2.5"/>'
    s += hair_front(c["hair"], c.get("turban", c["hcol"]) if c["hair"] == "turban" else c["hcol"])
    s += ('<ellipse cx="320" cy="364" rx="24" ry="12" fill="#E98A7A" opacity="0.4"/>'
          '<ellipse cx="480" cy="364" rx="24" ry="12" fill="#E98A7A" opacity="0.4"/>')
    s += eyes(lid, look, eye_mood, blink, c.get("glasses", False)).replace("SKIN", skin)
    s += brows(mood_brow, c["hcol"] if c["hair"] != "bald" else "#8A847E")
    s += f'<path d="M398,322 Q388,350 404,354" stroke="{OL}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if c.get("bindi"): s += '<circle cx="400" cy="262" r="7" fill="#C8323A"/>'
    if c.get("nosering"): s += '<circle cx="414" cy="352" r="8" fill="none" stroke="#E9B44C" stroke-width="3.5"/>'
    if c.get("mustache"):
        s += f'<path d="M362,372 Q382,360 400,368 Q418,360 438,372 Q430,384 400,378 Q370,384 362,372 Z" fill="{c["hcol"] if not c.get("grey") else "#CFCAC4"}" stroke="{OL}" stroke-width="2.5"/>'
        s += f'<g transform="translate(0,10)">{mouth(mouth_kind)}</g>'
    else:
        s += mouth(mouth_kind)
    return f'<g transform="rotate({tilt:.1f} 400 460)">{s}</g>'

def person_svg(name, la=(8, 10), ra=(8, 10), lprop="", rprop="", lid=0.15, look=0.0, brow="neutral",
               mth="smile", blink=False, tilt=0.0, lean=0.0, breathe=0.0, eye_mood="neutral", back=False):
    c = PEOPLE[name]; body = c.get("body", 1.0); skin = c["skin"]
    if back:
        s = torso(dict(c, kind="plain", vest=None, apron=False, strap=False, necklace=False), body)
        s += f'<path d="M372,420 L372,500 L428,500 L428,420 Z" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
        s += f'<path d="M352,492 Q400,520 448,492" stroke="{_dark(c["top"], 0.8)}" stroke-width="10" fill="none" stroke-linecap="round"/>'
        s += f'<ellipse cx="268" cy="322" rx="20" ry="30" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/><ellipse cx="532" cy="322" rx="20" ry="30" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>'
        s += hair_back(c["hair"], c.get("turban", c["hcol"]) if c["hair"] == "turban" else c["hcol"]).replace("SKIN", skin)
        return f'<g transform="translate(0,{breathe:.1f})">{s}</g>'
    ls = c["kind"] != "saree"
    arm_l, _ = arm(-1, la, skin, c["top"], c["trim"], lprop, body, ls)
    arm_r, _ = arm(1, ra, skin, c["top"], c["trim"], rprop, body, ls)
    s = torso(c, body)
    s += head(c, lid, look, brow, mth, blink, tilt, eye_mood)
    s += arm_l + arm_r
    return f'<g transform="rotate({lean:.1f} 400 1000) translate(0,{breathe:.1f})">{s}</g>'

@lru_cache(maxsize=300)
def _render(name, scale, key):
    kw = dict(key)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(800*scale)}" height="{int(1000*scale)}" viewBox="0 0 800 1000">'
           f'{person_svg(name, **kw)}</svg>')
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGBA")

def render(name, scale=1.0, **kw):
    for k in ("tilt", "lean", "look"):
        if k in kw: kw[k] = _q(kw[k], 1.0)
    if "breathe" in kw: kw["breathe"] = _q(kw["breathe"], 1.5)
    for k in ("la", "ra"):
        if k in kw: kw[k] = (_q(kw[k][0], 2.0), _q(kw[k][1], 2.0))
    if "lid" in kw: kw["lid"] = round(kw["lid"] * 10) / 10
    return _render(name, round(scale, 3), tuple(sorted(kw.items())))

# --------------------------------------------------------------------- behaviour
def blink_at(t, off=0.0):
    return ((t + off) % 3.4) < 0.12

def _m(x, y): return (800 - x, y)
S = math.sin
GESTURES = {
    # each returns (left_hand_xy, right_hand_xy)
    "rest": lambda t: (_m(560, 900), (560, 900)),
    "counter": lambda t: (_m(500, 860), (500, 860)),
    "explain": lambda t: (_m(560, 900), (680 + 18 * S(t * 4 + 1), 700 + 24 * S(t * 5))),
    "point": lambda t: (_m(500, 860), (735, 600 + 6 * S(t * 3))),
    "phone": lambda t: (_m(500, 860), (548, 330)),
    "think": lambda t: (_m(470, 760), (450, 440)),
    "shrug": lambda t: (_m(660, 600 + 10 * S(t * 3)), (660, 600 + 10 * S(t * 3))),
    "wave": lambda t: (_m(500, 860), (690 + 30 * S(t * 9), 260)),
    "cross": lambda t: (_m(310, 700), (310, 700)),
    "hold": lambda t: (_m(500, 860), (520, 760)),
    "show": lambda t: (_m(500, 860), (640, 640 + 8 * S(t * 3))),
    "cheer": lambda t: (_m(620, 200 + 20 * S(t * 8)), (620, 200 + 20 * S(t * 8 + 1))),
    "facepalm": lambda t: (_m(500, 860), (520, 250)),
    "type": lambda t: (_m(460 + 14 * S(t * 18), 880), (460 + 14 * S(t * 18 + 2), 880)),
    "stir": lambda t: (_m(500, 860), (600 + 40 * S(t * 5), 820 + 18 * S(t * 5 + 1.6))),
    "write": lambda t: (_m(480, 880), (470 + 30 * S(t * 7), 870 + 6 * S(t * 14))),
}

_STATE = {}
def act(name, t, gesture="rest", mood="neutral", talking=False, seed=0.0, lprop="", rprop="", look=None):
    """Return kwargs for render(): idle breathing, blinks, head bob while talking, mood face."""
    key = (name, round(seed, 3))
    st = _STATE.get(key)
    if st is None or t < st["last"] - 0.01 or t > st["last"] + 0.5:
        st = _STATE[key] = dict(g=gesture, pg=None, ts=-99.0, last=t)
    if gesture != st["g"]:
        st["pg"], st["g"], st["ts"] = st["g"], gesture, t
    st["last"] = t
    L, R = GESTURES[gesture](t + seed)
    b_ = (t - st["ts"]) / 0.35
    if st["pg"] and b_ < 1:
        b_ = b_ * b_ * (3 - 2 * b_)
        L0, R0 = GESTURES[st["pg"]](t + seed)
        L = (L0[0] + (L[0] - L0[0]) * b_, L0[1] + (L[1] - L0[1]) * b_); R = (R0[0] + (R[0] - R0[0]) * b_, R0[1] + (R[1] - R0[1]) * b_)
    L = (round(L[0] / 2) * 2, round(L[1] / 2) * 2); R = (round(R[0] / 2) * 2, round(R[1] / 2) * 2)
    faces = {"neutral": (0.15, "neutral", "smile"), "happy": (0.05, "happy", "grin"), "bored": (0.55, "flat", "flat"),
             "tired": (0.5, "sad", "sad"), "sad": (0.3, "sad", "sad"), "shock": (0.0, "up", "o"),
             "smug": (0.35, "happy", "smirk"), "angry": (0.25, "angry", "flat"), "worried": (0.2, "sad", "flat")}
    lid, br, m = faces[mood]
    if talking:
        k = int(t * 30)
        m = ["talk1", "talk2", "talk3", "talk2", "talk1", "smile"][(k // 2 + int(4 * math.sin(k * 0.7))) % 6]
    return dict(la=L, ra=R, lprop=lprop, rprop=rprop, lid=lid, brow=br, mth=m,
                blink=blink_at(t, seed), look=(look if look is not None else 3 * math.sin(t * 0.7 + seed)),
                tilt=(3 * math.sin(t * 6) if talking else 2 * math.sin(t * 1.1 + seed)),
                breathe=4 * math.sin(t * 2.2 + seed), lean=1.2 * math.sin(t * 0.9 + seed),
                eye_mood="happy_closed" if mood == "happy" and (t + seed) % 4 < 1.2 else "neutral")
