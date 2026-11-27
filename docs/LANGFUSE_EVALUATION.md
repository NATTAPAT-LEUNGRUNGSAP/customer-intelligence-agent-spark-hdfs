# ดูผลประเมินใน Langfuse

คำถามที่ส่งผ่านเว็บจะส่ง Trace ชื่อ `web-agent` เข้า Langfuse อัตโนมัติหลังประมวลผลจบ เปิดหน้า Tracing แล้วเลือกชื่อดังกล่าวเพื่อดู Input และ Output พร้อม SQL ตาราง หลักฐาน RAG ผล review การตรวจ OPA และข้อผิดพลาด รหัส Trace ตรงกับที่แสดงบนเว็บ คำตอบสำเร็จ ถามกลับ และล้มเหลวระหว่างประมวลผลถูกบันทึก โดยข้อมูลในเครื่องยังอยู่ที่ `reports/web-agent-<trace_id>.json`

ตั้งค่าการเชื่อมต่อในไฟล์ส่วนตัว `.private/langfuse/web.env` ด้วย `LANGFUSE_BASE_URL`, `LANGFUSE_PUBLIC_KEY` และ `LANGFUSE_SECRET_KEY` แล้วเริ่มเว็บใหม่ Compose โหลดไฟล์นี้เมื่อมีอยู่ SDK ส่งข้อมูลเบื้องหลัง การปรากฏในหน้า Tracing ขึ้นกับเวลารับและประมวลผลของ Langfuse และอาจต้องรีเฟรชหน้า

คะแนน Correctness และ Faithfulness ยังคำนวณด้วยสคริปต์ประเมินแยกต่างหาก Trace การใช้งานสดแสดงผลการทำงาน ส่วนคะแนนชุดทดสอบอยู่ในชื่อ `offline-analytics-evaluation`

เริ่มจาก [หน้าสรุป 40 ข้อ](../reports/evaluation-quadrants.html) แล้วกด **เปิดคะแนนทั้งสองใน Langfuse** ลิงก์ตั้งตัวกรองให้แล้ว ต้องเปิดบริการ Langfuse ที่ `localhost:3000` และเข้าสู่ระบบก่อน

| คะแนน | วิธีวัด | ผลชุดทดลอง |
|---|---|---|
| `sql_result_correctness` | เทียบผล Spark กับ Gold SQL ที่รันแยกบนข้อมูลเดียวกัน | 36/40 |
| `faithfulness_pass` | คำอธิบายผ่านเมื่อโมเดลผู้ตรวจให้ว่าทุกข้ออ้างมีหลักฐานรองรับ ข้อที่ไม่มีคะแนนนับเป็นไม่ผ่าน | 32/40 |
| `faithfulness` | คะแนนดิบเฉพาะข้อที่มีคำอธิบายให้ตรวจ | เฉลี่ย 1.00 จาก 32 ข้อ |

Langfuse เก็บและแสดงคะแนน ตัววัด Correctness ใช้โค้ด Python ส่วนตัวตรวจ Faithfulness ใช้ `qwen2.5:7b` ผ่าน Ollama ตัวตรวจจับข้อความผิดได้ 2 จาก 8 ในชุดควบคุม [ผลตรวจโดยละเอียด](../reports/FAITHFULNESS_EVIDENCE_AUDIT.md)

## ส่งคะแนนจากเครื่องที่ตั้งค่าแล้ว

ไฟล์ Compose และคีย์ของบริการในเครื่องอยู่ใน `.private/langfuse/` ใช้ Python ที่ติดตั้ง [Langfuse SDK](../requirements-langfuse.txt) แล้วรันสองคำสั่งตามลำดับ

```powershell
python scripts/local_langfuse.py reports/langfuse-expanded-40-scores.json
python scripts/local_langfuse.py reports/langfuse-expanded-40-scores.json --faithfulness-pass
```

ถ้าติดตั้ง SDK ใน `.private/langfuse/sdk` ให้ตั้ง `$env:PYTHONPATH = (Resolve-Path .private/langfuse/sdk).Path` ก่อนรัน การอ่านกลับจาก API ยืนยันคะแนนเดิม 144 รายการ และคะแนนผ่านเกณฑ์เพิ่มอีก 40 รายการ ข้อมูลที่ส่งมีเฉพาะคะแนนและข้อมูลกำกับการประเมิน ส่วนคำถาม SQL และผลรายลูกค้าเก็บในเครื่อง

หากจะให้คะแนนรอบใหม่ ให้ใช้ `python scripts/evaluate_hallucination.py --report <ผลชุดทดสอบที่รันเสร็จ> --output <ไฟล์คะแนนใหม่>` แล้วส่งไฟล์คะแนนใหม่นั้นเข้า Langfuse

ดู [วิธีรันชุดประเมิน](../evaluation/README.md) และ [ผลชุดเต็ม](../reports/BENCHMARK_FOLLOWUP.md)
