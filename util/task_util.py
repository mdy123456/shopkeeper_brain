"""
任务追踪工具模块

提供任务状态管理的工具函数
"""

import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

_running_tasks: Dict[str, Dict[str, Any]] = {}
_done_tasks: Dict[str, Dict[str, Any]] = {}


def add_running_task(task_id: str, task_info: Dict[str, Any] = None):
    """
    添加运行中的任务

    Args:
        task_id: 任务 ID
        task_info: 任务信息
    """
    if task_info is None:
        task_info = {}
    _running_tasks[task_id] = task_info
    logger.debug(f"任务 {task_id} 开始运行")


def add_done_task(task_id: str, task_info: Dict[str, Any] = None):
    """
    标记任务完成

    Args:
        task_id: 任务 ID
        task_info: 任务信息
    """
    if task_info is None:
        task_info = {}
    if task_id in _running_tasks:
        del _running_tasks[task_id]
    _done_tasks[task_id] = task_info
    logger.debug(f"任务 {task_id} 已完成")


def get_running_tasks() -> Dict[str, Dict[str, Any]]:
    """获取所有运行中的任务"""
    return _running_tasks.copy()


def get_done_tasks() -> Dict[str, Dict[str, Any]]:
    """获取所有已完成的任务"""
    return _done_tasks.copy()
