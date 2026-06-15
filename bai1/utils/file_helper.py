import os
def create_log_dir(dir_name):
    if not os.path.exists(dir_name):
        os.mkdir(dir_name)
# lỗi os.mkdir("logs") điều này sẽ chạy lần 2 thư mục đã tồn tại sẽ gặp lỗi FileExistsError vì thế em sẽ kiểm tra tồn tại trc khi tạo