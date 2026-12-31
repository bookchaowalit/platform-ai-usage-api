# ปล่อยรุ่นใหม่และย้อนกลับ

บริการนี้รันบนเครื่องของเจ้าของ ไม่มีที่ปล่อยบนคลาวด์ ภาพรวมอยู่ใน [16-deployment](../diagrams/16-deployment.md)

## ปล่อย

1. CI ของ commit ใน `main` ต้องผ่าน
2. จดรุ่นที่ใช้อยู่ไว้ก่อน: `git rev-parse HEAD`
3. `git pull --ff-only` ใน checkout ที่ systemd ชี้มา
4. ถ้าใช้ systemd: `systemctl --user restart solo-ai-usage-api solo-ai-usage-collector`

## ย้อนกลับ

1. `git switch --detach <รุ่นที่จดไว้>`
2. restart สองบริการเดิม
3. หลังแก้แล้ว กลับมาที่ `git switch main`

ข้อมูลเป็นไฟล์ใน `~/.local/state/solo-empire/ai-usage/` ไม่ต้องย้อนตามโค้ด ตัวเก็บเขียนไฟล์ใหม่ทับในรอบถัดไป

## ก่อนถือว่าเสร็จ

`python3 collector.py status --offline` แสดงโควตา และถ้าเปิด API ไว้ `curl http://127.0.0.1:3520/ready` ตอบ 200
