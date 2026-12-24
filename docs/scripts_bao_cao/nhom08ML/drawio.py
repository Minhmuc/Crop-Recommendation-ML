s=open('docs/hinh_bao_cao/quy_trinh_tong_the.drawio',encoding='utf-8').read(); B='&lt;br&gt;'
def r(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r(f'thống nhất định dạng,{B}loại bản ghi trùng',f'thống nhất định dạng,{B}chọn 18 cây chung cho B')
r(f'Kiểm định chéo 5 fold{B}(thang đo',f'Kiểm định chéo 5 fold từng bộ{B}(thang đo')
r(f'Chọn cấu hình có F1 macro{B}trung bình cao nhất,{B}huấn luyện lại trên{B}toàn tập train',f'Chọn một cấu hình chung{B}theo F1 macro trung bình A–B;{B}KNN: xét chênh train–kiểm định;{B}huấn luyện lại từng bộ')
r(f'Đánh giá một lần trên tập test:{B}Accuracy, F1 macro,{B}',f'Đánh giá trên tập test:{B}Accuracy, precision,{B}recall, F1 macro,{B}')
open('docs/hinh_bao_cao/nhom08ML/quy_trinh_tong_the.drawio','w',encoding='utf-8').write(s)
