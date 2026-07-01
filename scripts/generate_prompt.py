#!/usr/bin/env python3
"""
人物角色设定板提示词生成器
Character Sheet Prompt Generator

用法:
    python generate_prompt.py --style ancient_chinese --config character.yaml
    python generate_prompt.py --style anime --interactive
"""

import argparse
import os
import sys
import re
from pathlib import Path

TEMPLATES_DIR = Path(__file__).parent.parent / "templates"

# 默认参数值
DEFAULT_PARAMS = {
    "gender": "女性",
    "age": "20岁",
    "face_shape": "瓜子脸",
    "expression": "微笑",
    "eyebrow_type": "柳叶眉",
    "eye_type": "杏仁眼",
    "eye_temperament": "眼神温柔",
    "hair_style": "黑长发",
    "hair_accessories": "简约发饰",
    "height": "168cm",
    "temperament": "气质优雅",
    "outfit_description": "精美服饰",
    "outfit_colors": "和谐配色",
    "key_accessories": "精致配饰",
    "style_keywords": "超写实风格，质感光照，自然光线",
    "background": "纯白色背景",
    "quality_tags": "最高品质，细节丰富",
}

# 交互式提问配置
INTERACTIVE_FIELDS = [
    ("gender", "性别 (女性/男性)", "女性"),
    ("age", "外观年龄", "20岁"),
    ("face_shape", "脸型", "瓜子脸"),
    ("expression", "表情神态", "微笑"),
    ("eyebrow_type", "眉型", "柳叶眉"),
    ("eye_type", "眼型", "杏仁眼"),
    ("eye_temperament", "眼神气质", "眼神温柔"),
    ("hair_style", "发型发色", "黑长发"),
    ("hair_accessories", "发饰", "佩戴发饰"),
    ("height", "身高", "168cm"),
    ("temperament", "整体气质", "气质优雅"),
    ("outfit_description", "服饰描述", "精美服饰"),
    ("outfit_colors", "主要配色", "粉色+白色"),
    ("key_accessories", "关键配饰", "精致配饰"),
]


def load_template(style_name: str) -> str:
    """加载指定风格的模板文件"""
    template_path = TEMPLATES_DIR / f"{style_name}.md"
    if not template_path.exists():
        available = [f.stem for f in TEMPLATES_DIR.glob("*.md")]
        print(f"错误: 找不到风格模板 '{style_name}'")
        print(f"可用风格: {', '.join(available)}")
        sys.exit(1)
    
    with open(template_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # 提取中文提示词模板部分
    cn_match = re.search(r"## 中文提示词模板\s+```\s+(.*?)\s+```", content, re.DOTALL)
    if cn_match:
        return cn_match.group(1).strip()
    return content


def load_config(config_path: str) -> dict:
    """从YAML/JSON配置文件加载参数"""
    import json
    params = DEFAULT_PARAMS.copy()
    
    path = Path(config_path)
    if not path.exists():
        print(f"错误: 配置文件不存在 '{config_path}'")
        sys.exit(1)
    
    with open(path, "r", encoding="utf-8") as f:
        if path.suffix in ['.yaml', '.yml']:
            try:
                import yaml
                data = yaml.safe_load(f)
            except ImportError:
                print("警告: 未安装pyyaml，尝试以JSON格式解析")
                data = json.load(f)
        else:
            data = json.load(f)
    
    params.update(data)
    return params


def interactive_mode() -> dict:
    """交互式收集参数"""
    params = DEFAULT_PARAMS.copy()
    print("=" * 50)
    print("人物角色设定板 - 交互式提示词生成器")
    print("=" * 50)
    print("(直接回车使用默认值)\n")
    
    for key, prompt, default in INTERACTIVE_FIELDS:
        value = input(f"{prompt} [{default}]: ").strip()
        params[key] = value if value else default
    
    return params


def fill_template(template: str, params: dict) -> str:
    """将参数填充到模板中"""
    result = template
    for key, value in params.items():
        placeholder = "{{" + key + "}}"
        result = result.replace(placeholder, str(value))
    
    # 检查是否有未替换的变量
    remaining = re.findall(r"\{\{(\w+)\}\}", result)
    if remaining:
        print(f"注意: 以下变量未填充，使用默认值: {', '.join(remaining)}")
        for key in remaining:
            placeholder = "{{" + key + "}}"
            result = result.replace(placeholder, DEFAULT_PARAMS.get(key, f"[{key}]"))
    
    return result


def extract_negative_prompt(style_name: str) -> str:
    """从模板中提取负面提示词"""
    template_path = TEMPLATES_DIR / f"{style_name}.md"
    with open(template_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    neg_match = re.search(r"## 负面提示词\s+```\s+(.*?)\s+```", content, re.DOTALL)
    if neg_match:
        return neg_match.group(1).strip()
    return "(worst quality, low quality:1.4), deformed, blurry, multiple characters"


def list_styles():
    """列出所有可用风格"""
    print("可用的风格模板:")
    print("-" * 50)
    style_descriptions = {
        "base": "通用基础模板",
        "ancient_chinese": "国风古风汉服（推荐）",
        "realistic": "真人写实风格",
        "anime": "动漫二次元风格",
        "modern": "现代都市风格",
        "sci-fi": "科幻赛博风格",
        "fantasy": "西式奇幻风格",
    }
    for f in sorted(TEMPLATES_DIR.glob("*.md")):
        name = f.stem
        desc = style_descriptions.get(name, "")
        print(f"  {name:20s} - {desc}")


def main():
    parser = argparse.ArgumentParser(
        description="人物角色设定板提示词生成器",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python generate_prompt.py --list
  python generate_prompt.py --style ancient_chinese --interactive
  python generate_prompt.py --style anime --config my_char.json
        """
    )
    parser.add_argument("--style", "-s", default="base", help="风格模板名称")
    parser.add_argument("--config", "-c", help="配置文件路径 (JSON/YAML)")
    parser.add_argument("--interactive", "-i", action="store_true", help="交互式输入")
    parser.add_argument("--list", "-l", action="store_true", help="列出所有可用风格")
    parser.add_argument("--output", "-o", help="输出到文件")
    parser.add_argument("--no-negative", action="store_true", help="不输出负面提示词")
    
    args = parser.parse_args()
    
    if args.list:
        list_styles()
        return
    
    # 加载模板
    template = load_template(args.style)
    
    # 获取参数
    if args.config:
        params = load_config(args.config)
    elif args.interactive:
        params = interactive_mode()
    else:
        params = DEFAULT_PARAMS.copy()
        print("提示: 使用 --interactive 进入交互模式，或使用 --config 指定配置文件")
        print("使用默认参数生成...\n")
    
    # 生成提示词
    prompt = fill_template(template, params)
    
    # 输出结果
    output = []
    output.append("=" * 60)
    output.append("【正面提示词 / Positive Prompt】")
    output.append("=" * 60)
    output.append(prompt)
    
    if not args.no_negative:
        output.append("")
        output.append("=" * 60)
        output.append("【负面提示词 / Negative Prompt】")
        output.append("=" * 60)
        output.append(extract_negative_prompt(args.style))
    
    output.append("")
    output.append("=" * 60)
    output.append("【推荐参数】")
    output.append("=" * 60)
    output.append("尺寸: 864x1152 (竖版3:4)")
    output.append("模型: 根据风格选择 (即梦/Midjourney/SD/Seedream)")
    output.append("建议生成数量: 2-4张")
    
    result = "\n".join(output)
    
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"提示词已保存到: {args.output}")
    else:
        print(result)


if __name__ == "__main__":
    main()
