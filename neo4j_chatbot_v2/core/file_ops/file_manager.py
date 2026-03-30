"""
文件管理器
==========
处理文件创建等操作。
"""

import os
from typing import Tuple


class FileManager:
    """文件管理器"""

    @staticmethod
    def create_file(filename: str) -> Tuple[bool, str, str]:
        """
        创建文件

        Args:
            filename: 文件名

        Returns:
            (成功标志, 绝对路径, 错误信息)
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write('')
            abs_path = os.path.abspath(filename)
            return True, abs_path, ""
        except Exception as e:
            return False, "", str(e)

    @staticmethod
    def file_exists(filename: str) -> bool:
        """检查文件是否存在"""
        return os.path.exists(filename)

    @staticmethod
    def get_abs_path(filename: str) -> str:
        """获取绝对路径"""
        return os.path.abspath(filename)
