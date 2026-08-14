import chainlit as cl
import json
import asyncio

# Mock Data / Generator untuk Rencana 5 Part
def get_mock_5part_data(topic: str):
    clean_topic = topic.strip()
    slots = ["Siang (13.00 WIB)", "Siang (13.00 WIB)", "Sore (16.30 WIB)", "Malam (19.00 WIB)", "Malam (20.00 WIB)"]
    return [
        {
            "part_num": i,
            "title": f"Part {i} - Seri Utama {clean_topic}",
            "slot": slots[i-1],
            "playlist": clean_topic,
            "visual_keyword": "cinematic aesthetic rainy coffee shop slowmo",
            "hook": f"Untukmu yang sedang lelah, ini rahasia {clean_topic.lower()} Part {i}...",
            "caption": f"{clean_topic} (Part {i}) 🌿\n\nSelf reminder harian penenang batin... ✨\n\n#RuangTeduh #SelfReminder",
            "slides": [
                {"title": "SLIDE 1 (COVER/HOOK)", "header": f"RAHASIA {clean_topic.upper()} P{i}", "isi": "\"Untukmu jiwa yang lelah...\""},
                {"title": "SLIDE 2 (KONTEKS BATIN)", "header": "MENJAGA DALAM KELELAHAN", "isi": "\"Di tengah himpitan tugas duniawi...\""},
                {"title": "SLIDE 3 (INTI DALIL)", "header": "LANDASAN UTAMA 🤲", "isi": f"\"Barangsiapa yang senantiasa menjaga keistiqamahan...\"", "riwayat": "(HR. Muslim)"},
                {"title": "SLIDE 4 (TADABBUR)", "header": "BENTENG KESUCIAN JIWA", "isi": "\"Ketenangan hadir dari rasa percaya pada-Nya.\""},
                {"title": "SLIDE 5 (CLOSING & BRIDGING)", "header": "CLOSING", "isi": f"\"Simak seri lengkapnya di playlist '{clean_topic}'\"", "cta": "(Cek keranjang kuning✨)"}
            ]
        } for i in range(1, 6)
    ]

# ------------------------------------------------------------------
# EVENT HANDLERS CHAINLIT
# ------------------------------------------------------------------
@cl.on_chat_start
async def start():
    welcome_text = """
# 🌿 Ruang Teduh — TikTok Auto Content Dashboard
> 📊 **ANALYTICS REALTIME:** Live Monitoring Active • ⏰ Optimal: Siang (13.00 WIB), Sore (16.30 WIB), Malam (19.00 WIB)

---
Selamat datang Kak Donny! Ketik topik utama di kolom chat bawah atau pilih salah satu preset untuk langsung meracik **5 Part Serial FYP TikTok**.
"""
    actions = [
        cl.Action(name="preset_topic", payload={"topic": "3 Syarat Utama Pintu Taubat"}, label="💡 3 Syarat Pintu Taubat"),
        cl.Action(name="preset_topic", payload={"topic": "Keutamaan Sedekah Subuh"}, label="💡 Keutamaan Sedekah Subuh"),
        cl.Action(name="preset_topic", payload={"topic": "Ciri-ciri Wanita Ahli Surga"}, label="💡 Wanita Ahli Surga")
    ]
    await cl.Message(content=welcome_text, actions=actions).send()

@cl.action_callback("preset_topic")
async def on_preset(action: cl.Action):
    topic = action.payload.get("topic")
    await process_and_display_plan(topic)

@cl.on_message
async def on_message(message: cl.Message):
    await process_and_display_plan(message.content)

async def process_and_display_plan(topic: str):
    loading_msg = cl.Message(content=f"🧠 **Sedang meracik strategi & script 5 Part untuk:** `{topic}`...")
    await loading_msg.send()
    
    parts_data = get_mock_5part_data(topic)
    await loading_msg.update(content=f"✅ **Gebrakan Emas 5 Part Berhasil Diracik untuk Topik:** `{topic}`")
    
    # Render setiap Part ke Message Card
    for p in parts_data:
        part_num = p['part_num']
        slides_formatted = ""
        for s in p['slides']:
            riwayat_str = f"\n  - *Riwayat:* {s['riwayat']}" if 'riwayat' in s else ""
            cta_str = f"\n  - *CTA:* {s['cta']}" if 'cta' in s else ""
            slides_formatted += f"  * **{s['title']}**\n    *Header:* {s['header']}\n    *Isi:* {s['isi']}{riwayat_str}{cta_str}\n"

        card_md = f"""
### 📌 PART {part_num}/5: {p['title']}
* **⏰ Slot Upload:** `{p['slot']}`
* **📂 Target Playlist:** `{p['playlist']}`
* **🎨 Visual Concept Prompt:** `{p['visual_keyword']}`

---
#### 📝 Caption (Copy-Paste):
```text
{p['caption']}
