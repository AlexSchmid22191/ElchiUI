from PyInstaller.utils.hooks import collect_data_files

datas = collect_data_files('elchi_ui', includes=['resources/**'])
