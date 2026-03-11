#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量重命名图片脚本
支持 jpg/png/gif/webp 格式，按序号命名，可自定义前缀
"""

import os
import sys
import logging
import argparse
from pathlib import Path
from datetime import datetime

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('rename_log.log', encoding='utf-8')
    ]
)
logger = logging.getLogger(__name__)

# 支持的图片格式
SUPPORTED_FORMATS = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}


def get_image_files(folder_path: Path) -> list:
    """获取文件夹中所有支持的图片文件"""
    image_files = []
    for file in folder_path.iterdir():
        if file.is_file() and file.suffix.lower() in SUPPORTED_FORMATS:
            image_files.append(file)
    # 按文件名排序，保证顺序一致
    image_files.sort(key=lambda x: x.name.lower())
    return image_files


def generate_new_name(prefix: str, index: int, original_ext: str) -> str:
    """生成新的文件名"""
    return f"{prefix}{index:03d}{original_ext}"


def check_safety(folder_path: Path, prefix: str, image_files: list, start_num: int) -> tuple:
    """安全检查：检查是否会覆盖现有文件"""
    conflicts = []
    new_names = set()
    
    for i, file in enumerate(image_files, start=start_num):
        new_name = generate_new_name(prefix, i, file.suffix)
        new_path = folder_path / new_name
        
        # 检查新文件名是否与现有文件冲突（排除自身）
        if new_path.exists() and new_path != file:
            conflicts.append((file.name, new_name))
        
        # 检查新文件名之间是否有冲突
        if new_name in new_names:
            conflicts.append((file.name, new_name, "duplicate"))
        new_names.add(new_name)
    
    return conflicts


def batch_rename(folder_path: str, prefix: str = "img_", start_num: int = 1, dry_run: bool = False) -> dict:
    """
    批量重命名图片文件
    
    Args:
        folder_path: 目标文件夹路径
        prefix: 文件名前缀
        start_num: 起始序号
        dry_run: 仅预览，不实际执行
    
    Returns:
        重命名结果统计
    """
    result = {
        'success': 0,
        'failed': 0,
        'skipped': 0,
        'conflicts': []
    }
    
    folder = Path(folder_path)
    
    # 验证文件夹
    if not folder.exists():
        logger.error(f"文件夹不存在：{folder_path}")
        return result
    
    if not folder.is_dir():
        logger.error(f"路径不是文件夹：{folder_path}")
        return result
    
    # 获取图片文件
    image_files = get_image_files(folder)
    
    if not image_files:
        logger.warning(f"文件夹中没有找到支持的图片文件（支持：{', '.join(SUPPORTED_FORMATS)}）")
        return result
    
    logger.info(f"找到 {len(image_files)} 个图片文件")
    
    # 安全检查
    conflicts = check_safety(folder, prefix, image_files, start_num)
    if conflicts:
        logger.error(f"发现 {len(conflicts)} 个命名冲突：")
        for conflict in conflicts:
            if len(conflict) > 2:
                logger.error(f"  {conflict[0]} -> {conflict[1]} (重复命名)")
            else:
                logger.error(f"  {conflict[0]} -> {conflict[1]} (文件已存在)")
            result['conflicts'].append(conflict)
        
        if not dry_run:
            logger.error("存在冲突，重命名已取消。使用 --dry-run 预览或使用 --force 强制执行")
            return result
    
    # 执行重命名
    logger.info(f"开始重命名，前缀：{prefix}, 起始序号：{start_num}")
    
    for i, file in enumerate(image_files, start=start_num):
        new_name = generate_new_name(prefix, i, file.suffix)
        new_path = folder / new_name
        
        # 如果新文件名与原文件名相同，跳过
        if file.name == new_name:
            logger.info(f"跳过：{file.name} (名称未变化)")
            result['skipped'] += 1
            continue
        
        if dry_run:
            logger.info(f"[预览] {file.name} -> {new_name}")
            result['success'] += 1
        else:
            try:
                file.rename(new_path)
                logger.info(f"重命名：{file.name} -> {new_name}")
                result['success'] += 1
            except Exception as e:
                logger.error(f"重命名失败 {file.name}: {str(e)}")
                result['failed'] += 1
    
    return result


def main():
    parser = argparse.ArgumentParser(
        description='批量重命名文件夹中的图片文件',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python batch_rename_images.py /path/to/images
  python batch_rename_images.py /path/to/images --prefix photo_
  python batch_rename_images.py /path/to/images --start 100
  python batch_rename_images.py /path/to/images --dry-run
  python batch_rename_images.py /path/to/images --force
        """
    )
    
    parser.add_argument('folder', help='目标文件夹路径')
    parser.add_argument('--prefix', '-p', default='img_', help='文件名前缀 (默认：img_)')
    parser.add_argument('--start', '-s', type=int, default=1, help='起始序号 (默认：1)')
    parser.add_argument('--dry-run', '-n', action='store_true', help='仅预览，不实际执行')
    parser.add_argument('--force', '-f', action='store_true', help='强制重命名，即使存在冲突')
    
    args = parser.parse_args()
    
    logger.info("=" * 60)
    logger.info("批量重命名图片工具")
    logger.info("=" * 60)
    logger.info(f"目标文件夹：{args.folder}")
    logger.info(f"前缀：{args.prefix}")
    logger.info(f"起始序号：{args.start}")
    logger.info(f"预览模式：{'是' if args.dry_run else '否'}")
    logger.info(f"强制模式：{'是' if args.force else '否'}")
    logger.info("=" * 60)
    
    result = batch_rename(
        folder_path=args.folder,
        prefix=args.prefix,
        start_num=args.start,
        dry_run=args.dry_run
    )
    
    logger.info("=" * 60)
    logger.info("重命名完成")
    logger.info(f"成功：{result['success']}")
    logger.info(f"失败：{result['failed']}")
    logger.info(f"跳过：{result['skipped']}")
    if result['conflicts']:
        logger.warning(f"冲突：{len(result['conflicts'])}")
    logger.info(f"日志文件：rename_log.log")
    logger.info("=" * 60)
    
    return 0 if result['failed'] == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
