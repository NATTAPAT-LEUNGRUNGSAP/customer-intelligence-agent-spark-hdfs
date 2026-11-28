# สถานะโปรเจกต์

- เว็บหลักใช้ Spark และ HDFS ค้นนิยามจาก RAG ตรวจ SQL และผลด้วย OPA ก่อนส่งคำตอบ รองรับการดูคอลัมน์และวิเคราะห์ยอดขายแยกตามสินค้า
- เว็บส่ง Trace เข้า Langfuse อัตโนมัติ ผลประเมินชุดเดิม 40 ข้อรอบวันที่ 27 พฤศจิกายน 2026 ได้ Correctness 38/40 และ Faithfulness Pass 33/40 อ่านกลับผ่าน API แล้ว [หน้าสรุป](evaluation-quadrants.html)
- ผล SQL ก่อนและหลังแก้ พร้อมข้อจำกัดของตัวตรวจคำอธิบาย อยู่ใน [รายงานผลประเมิน](BENCHMARK_FOLLOWUP.md)
- เริ่มใช้งานจาก [README](../README.md) และเริ่มแก้โค้ดจาก [คู่มือส่งต่องาน](../docs/CODE_HANDOFF.md)
- [เอกสารและบันทึกก่อนจัดระเบียบ](https://github.com/NATTAPAT-LEUNGRUNGSAP/customer-intelligence-agent-spark-hdfs/tree/3f345394ecbe73e16694b83149eea04da7ead403)
