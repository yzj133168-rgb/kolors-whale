#!/usr/bin/env python3
"""Dr.唐的第一个真接口练习：用硅基流动免费生图 API 生成一张图。

只用 Python 标准库，不用装任何包。
Key 不写进代码里，从环境变量 SILICONFLOW_API_KEY 读取。

用法（在终端里，先后两步）：
    1. export SILICONFLOW_API_KEY="sk-你的 Key"   # Key 只放自己电脑的环境变量里，别截图发聊天
    2. python3 siliconflow_first_image.py "一只紫色小鲸鱼在星空下游泳"

图片默认保存在当前目录，文件名形如 kolors_20261206_093000.png。
生图一般要等 10-60 秒，别急着关。
"""
import json
import os
import sys
import urllib.request
import urllib.error
from datetime import datetime
from pathlib import Path

# 硅基流动国内站接口（2026-12-06 核对：Dify 插件文档与多个开源实现一致）
API_URL = "https://api.siliconflow.cn/v1/images/generations"
# 免费模型：可图 Kolors（硅基流动定价页标为免费，免费额度的具体限速以控制台为准）
MODEL = "Kwai-Kolors/Kolors"


def main() -> int:
    prompt = sys.argv[1] if len(sys.argv) > 1 else "一只紫色小鲸鱼在星空下游泳，电影感，干净留白"
    api_key = os.environ.get("SILICONFLOW_API_KEY")
    if not api_key:
        print("还没读到 Key：先执行 export SILICONFLOW_API_KEY=\"sk-你的 Key\" 再跑。")
        print("拿 Key 的路：cloud.siliconflow.cn 登录 → 左侧「API 密钥」→ 新建密钥。")
        return 1

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "image_size": "1024x1024",
        "batch_size": 1,
        "num_inference_steps": 20,
        "guidance_scale": 7.5,
    }
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    print(f"正在生成：{prompt}")
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            result = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print(f"请求失败：HTTP {e.code}，{e.read().decode('utf-8', 'ignore')[:300]}")
        print("常见原因：Key 错了 / 免费额度用完 / 模型名变了，先去控制台核对。")
        return 1

    images = result.get("data") or result.get("images") or []
    if not images:
        print("接口回来了，但没给图片，原始返回：", json.dumps(result, ensure_ascii=False)[:500])
        return 1

    url = images[0].get("url")
    if not url:
        print("返回里没有图片链接，原始返回：", json.dumps(result, ensure_ascii=False)[:500])
        return 1

    out = Path(f"kolors_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png")
    urllib.request.urlretrieve(url, out)
    print(f"搞定！图片已保存：{out.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
