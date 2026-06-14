"""
ARC-AGI-3 Agent - Environments
يحتوي على جميع البيئات المستخدمة في المشروع
"""

import numpy as np
from collections import deque

class FairARC3Env:
    """بيئة عادلة مع مكافأة دقيقة"""
    
    COLORS = [
        '#000000', '#0074D9', '#FF4136', '#2ECC40', '#FFDC00',
        '#AAAAAA', '#F012BE', '#FF851B', '#7FDBFF', '#870C25',
        '#001f3f', '#01FF70', '#3D9970', '#B10DC9', '#85144b', '#111111'
    ]
    
    def __init__(self, width=64, height=64):
        self.width = width
        self.height = height
        self.num_colors = 16
        self.grid = None
        self.original_grid = None
        self.target_grid = None
        self.target_mask = None
        self.agent_pos = None
        self.steps = 0
        self.history = deque(maxlen=10)
        self.task_rule = None
    
    # ... (الكود الكامل من الخلايا السابقة)

class ExtremeARC3EnvFixed(FairARC3Env):
    """بيئة قصوى مع تصليح bugs"""
    # ... (الكود الكامل)

class LegendaryARC3Env(ExtremeARC3EnvFixed):
    """بيئة أسطورية"""
    # ... (الكود الكامل)
