#!/usr/bin/env python3

import os
import shutil

# --------------------------------------------------------
reorg_dir = "/home/ayushi/Projects_2019/L2_accent/cmu_us_bdl_arctic/wav"
remove_files = open('./oovs_aligned.txt')
remove_dirs = ("match")
# ---------------------------------------------------------

for root, dirs, files in os.walk(reorg_dir):
    for name in files:
        if name in remove_files:
            os.remove(root+"/"+name)
'''
    for dr in dirs:
        if dr in remove_dirs:
            shutil.rmtree(root+"/"+dr)
'''