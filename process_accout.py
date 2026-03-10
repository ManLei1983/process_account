import os
import json
import re

# ================= 配置区 (在此修改路径和文件名) =================
CONFIG = {
    "base_save_dir": "./game_accounts_output",  # 总输出根目录
    "txt_subdir": "txt_files",  # TXT子目录名称
    "json_subdir": "json_files",  # JSON子目录名称
    "txt_name_format": "group_{group_id}.txt",  # TXT文件名模板
    "json_name_format": "group_{group_id}.json",  # JSON文件名模板
}

# 模拟原始数据
raw_data = """
newqwer100aa101
newqwer100aa102
newqwer100aa103
newqwer100aa104
newqwer100aa105
newqwer100aa106
newqwer100aa107
newqwer100aa108
newqwer101aa101
newqwer101aa102
newqwer101aa103
newqwer101aa104
newqwer101aa105
newqwer101aa106
newqwer101aa107
newqwer101aa108
newqwer102aa101
newqwer102aa102
newqwer102aa103
newqwer102aa104
newqwer102aa105
newqwer102aa106
newqwer102aa107
newqwer102aa108
newqwer103aa101
newqwer103aa102
newqwer103aa103
newqwer103aa104
newqwer103aa105
newqwer103aa106
newqwer103aa107
newqwer103aa108

newqwer104aa101
newqwer104aa102
newqwer104aa103
newqwer104aa104
newqwer104aa105
newqwer104aa106
newqwer104aa107
newqwer104aa108

newqwer105aa101
newqwer105aa102
newqwer105aa103
newqwer105aa104
newqwer105aa105
newqwer105aa106
newqwer105aa107
newqwer105aa108

newqwer106aa101
newqwer106aa102
newqwer106aa103
newqwer106aa104
newqwer106aa105
newqwer106aa106
newqwer106aa107
newqwer106aa108
"""


def save_accounts_task(data_str):
    # 1. 清洗数据
    accounts = [line.strip() for line in data_str.strip().split("\n") if line.strip()]

    # 2. 创建目录结构
    txt_dir = os.path.join(CONFIG["base_save_dir"], CONFIG["txt_subdir"])
    json_dir = os.path.join(CONFIG["base_save_dir"], CONFIG["json_subdir"])

    for path in [txt_dir, json_dir]:
        if not os.path.exists(path):
            os.makedirs(path)
            print(f"已创建目录: {path}")

    # 3. 每8个为一组处理
    for i in range(0, len(accounts), 8):
        batch = accounts[i : i + 8]
        if not batch:
            continue

        # 提取中间数字作为 group_id (例如 newqwer101aa... 提取 101)
        match = re.search(r"qwer(\d+)aa", batch[0])
        group_id = match.group(1) if match else str(100 + i // 8)

        # --- 处理 TXT 格式 ---
        txt_filename = CONFIG["txt_name_format"].format(group_id=group_id)
        txt_full_path = os.path.join(txt_dir, txt_filename)

        with open(txt_full_path, "w", encoding="utf-8") as f:
            for acc in batch:
                # 提取后缀用于 账号|后缀 格式
                m = re.search(r"qwer(\d+)aa", acc)
                suffix = m.group(1) if m else "000"
                # 写入一行并换行
                f.write(f"{acc}|{suffix}\n")

        # --- [格式 2] 写入 JSON (匹配你提供的新样式) ---
        json_filename = CONFIG["json_name_format"].format(group_id=group_id)
        json_path = os.path.join(json_dir, json_filename)

        # 构建 accounts 数组内容
        accounts_list = []
        for idx, acc in enumerate(batch):
            accounts_list.append(
                {
                    "Completionstatus": False,
                    "ID": idx + 1,
                    "account": acc,
                    "status": [False] * 5,
                }
            )
        group_id_int = int(group_id) if group_id.isdigit() else 0
        # 构建完整的 JSON 对象
        final_json_data = {
            "Completionstatus": False,
            "accounts": accounts_list,
            "group": group_id_int,
        }

        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(final_json_data, f, indent=2, ensure_ascii=False)

        print(f">>> 组 {group_id} 处理完毕: {txt_filename} & {json_filename}")


if __name__ == "__main__":
    save_accounts_task(raw_data)
    print("\n所有文件已分类保存至子目录中。")
