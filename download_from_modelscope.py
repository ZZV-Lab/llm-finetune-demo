# 从魔搭下载模型 - 修复版
from modelscope import snapshot_download

# 魔搭模型
model_name = "qwen/Qwen2-7B-Instruct"

# 指定下载路径（你要的固定路径）
save_path = "/root/llm_finetune/qwen2_7b_model"

print("开始从魔搭下载模型：", model_name)
print("下载到路径：", save_path)

# 修复参数，100%能用
snapshot_download(
    model_id=model_name,
    cache_dir=save_path
)

print("✅ 模型下载完成！路径：", save_path)
