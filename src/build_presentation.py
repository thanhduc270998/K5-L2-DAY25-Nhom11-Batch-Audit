"""Build five text/chart-only slides from current lab artifacts; no VF images."""
import csv,json,textwrap
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
ROOT=Path(__file__).resolve().parents[1]
def main():
 k=ROOT/'ket-qua';d=json.loads((k/'diagnosis.json').read_text());a=list(csv.DictReader((k/'audit_log.csv').open()));q=list(csv.DictReader((k/'qc.csv').open()))
 before=json.loads((k/'batch_report.json').read_text());after=json.loads((k/'batch_report_sau_sua.json').read_text())
 def metric(doc,lot,rule,key):return next(e for e in doc if e['lot']==lot)['evidence']['rules'][rule]['evidence'][key]
 opened=sum(r['opened']=='Y' for r in a)
 slides=[('01 / Lỗi được xác minh và phép sửa',[
  'Lo4 · Car: 3 mẫu co nhỏ so xe thật. Nhân dài/rộng/cao 1,16 cho 135 box, giữ tâm.',
  f"Tỷ lệ Car trọn Bảng 4.3: 0 → {metric(after,'lo4','batch_rule_size','inside_table_share_car'):.1%}.",
  'Lo6 · Car: 3 mẫu nâng cao. Hạ z 0,50 m cho 128 box; chưa sửa Cyclist/Pedestrian.',
  f"Median đáy − ground Car: {metric(before,'lo6','batch_rule_base','median_base_minus_ground_car'):.3f} → {metric(after,'lo6','batch_rule_base','median_base_minus_ground_car'):.3f} m.",
  'Nhãn tham chiếu do AI hỗ trợ; chưa phải ground truth độc lập.']),
 ('02 / Ngân sách và cách kiểm',[
  f'{opened}/40 lượt: 10 lượt T1 + 18 lượt chọn sửa + 4 lượt xác minh trên box khác; còn {40-opened}.',
  f'QC tách ngân sách: {len(q)} box; lo1–lo6 lần lượt 10, 10, 10, 9, 12, 9; seed 11.',
  'Xem camera + LiDAR dựng cục bộ. Nhật ký ghi reviewer AI, không giả lập thành viên P1–P5.',
  'T1 đổi sang s03f21: đã đo 3 cost và chạy 9 rules Day24; chưa thao tác UI CVAT. Kế hoạch chưa push trước hạn.']),
 ('03 / Cảnh báo đúng và giới hạn',[
  'L-SIZE lo4 và L-Z Car lo6 được mẫu ảnh/LiDAR ủng hộ; số cờ tự động 516 → 407 sau sửa.',
  'Lo1/lo5: các mẫu Cyclist/Pedestrian bao cây; lệch ground không phải lý do dịch z cả class.',
  'Lo2: điểm chỉ trên mặt nhìn thấy gây lệch centroid. Chưa xác nhận L-XY cả lô.',
  'Lo3: hướng Cyclist–Car chỉ là tín hiệu; chưa đủ bằng chứng để xoay cả class.',
  'Luật tự động chỉ phủ E2/E3/E6; mã chưa đo ghi null.']),
 ('04 / Quyết định và điều còn bỏ sót',[
  'Rework: lo1, lo4, lo5, lo6. Hold: lo2, lo3. Không phát hành lô nào như ground truth.',
  'E6 chính theo QC: 4/10, 3/10, 3/10, 4/9, 4/12, 4/9; nguồn lỗi model là giả thuyết làm việc.',
  'Lo2/lo3 được máy gợi ý Release nhưng giữ Hold: 50% mẫu lỗi chính, bất định chưa giải được.',
  'Điều quan sát mới: lo6 còn 3 Cyclist nâng cao; nhiều box ma có hàng trăm điểm.',
  'Không có đáp án Coach/T7; chưa tổ chức phản biện. Một E6 lo6 độ tin cậy thấp cần người rà lại.']),
 ('05 / Bài học và bước chốt',[
  'Có nhiều điểm trong box không có nghĩa là đúng vật thể: cây tạo false positive có mật độ cao.',
  'Số cờ giảm không đủ để Release. Kiểm mẫu độc lập sau sửa và tách lỗi model chung khỏi lỗi cả lô.',
  '60 đánh giá AI không thay thế ground truth chuyên gia cho toàn bộ 1.092 box; chưa phủ đủ E5/E8.',
  'T1: công 0,5 / 6,8 / 7,3 sau đổi hệ trục v1; cần phân xử yaw bất đồng, rà nhãn AI và xác nhận cá nhân.',
  'Hai file sửa đã lưu; tạo task CVAT riêng bị chặn bởi hạn mức xét duyệt. Chưa tạo tag hoặc push.'])]
 plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
 with PdfPages(k/'present.pdf') as pdf:
  for title,bullets in slides:
   fig=plt.figure(figsize=(16,9),facecolor='#f4f7fb')
   fig.text(.055,.91,title,fontsize=27,weight='bold',color='#16324f')
   fig.text(.055,.855,'NHÓM 11 · DAY25 · BẢN THAM CHIẾU AI / CHƯA CHỐT NỘP',fontsize=12,color='#526579')
   y=.755
   for b in bullets:
    wrapped=textwrap.fill(b,width=89)
    fig.text(.06,y,'•',fontsize=20,color='#087f8c',va='top')
    fig.text(.085,y,wrapped,fontsize=19,color='#172b3a',va='top',linespacing=1.45)
    y-=.055*len(wrapped.splitlines())+.04
   fig.text(.055,.035,'Nguồn: audit_log.csv · fix_log.csv · qc.csv · batch_report*.json · diagnosis.json',fontsize=11,color='#526579')
   pdf.savefig(fig);plt.close(fig)
 print(k/'present.pdf')
if __name__=='__main__':main()
