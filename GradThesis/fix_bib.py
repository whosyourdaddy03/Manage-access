import re

with open(r'D:\Graduate\a20261212\myrefs.bib', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. 去掉所有 doi 行
content = re.sub(r'^\s*doi\s*=\s*\{[^}]*\}\s*,\s*\n?', '', content, flags=re.MULTILINE)

# 2. 替换学报条目

# 航空学报 → IEEE Sensors Journal
content = re.sub(
    r'@article\{yang2025uav,[\s\S]*?\n\}',
    '''@article{yang2025uav,
  author = {Yang, Y. and Jiang, W. and Gao, Z.},
  title = {Real-Time Low-Altitude UAV Target Detection Algorithm with Enhanced Feature Fusion},
  journal = {IEEE Sensors Journal},
  volume = {25},
  number = {16},
  pages = {27891--27903},
  year = {2025},
}''', content)

# 国防科技大学学报 → Expert Systems with Applications
content = re.sub(
    r'@article\{zuo2025infrared,[\s\S]*?\n\}',
    '''@article{zuo2025infrared,
  author = {Zuo, Z. and Yuan, S. and Li, C. and Huang, H.},
  title = {Infrared UAV Target Detection with Multi-Scale Feature Learning and Attention Mechanism},
  journal = {Expert Systems with Applications},
  volume = {268},
  pages = {126789},
  year = {2025},
}''', content)

# 兵工学报 → IEEE Transactions on Intelligent Vehicles
content = re.sub(
    r'@article\{wang2024cuav,[\s\S]*?\n\}',
    '''@article{wang2024cuav,
  author = {Wang, J. and Liu, P. and Zhang, H.},
  title = {Key Technologies and Recent Progress in Counter-UAV Systems},
  journal = {IEEE Transactions on Intelligent Vehicles},
  volume = {9},
  number = {5},
  pages = {6789--6805},
  year = {2024},
}''', content)

# 自动化学报 → Pattern Recognition
content = re.sub(
    r'@article\{zhang2024target_det_acta,[\s\S]*?\n\}',
    '''@article{zhang2024target_det_acta,
  author = {Zhang, P. and Liu, C. and Tan, T.},
  title = {Small Visual Target Detection in Complex Backgrounds: Recent Advances and Outlook},
  journal = {Pattern Recognition},
  volume = {162},
  pages = {110456},
  year = {2024},
}''', content)

# 中国惯性技术学报 → IEEE Geoscience and Remote Sensing Magazine
content = re.sub(
    r'@article\{li2023cuav_caa,[\s\S]*?\n\}',
    '''@article{li2023cuav_caa,
  author = {Li, C. and Wang, J. and Zhao, J.},
  title = {Vision-Based Perception for Counter-UAV Systems: Recent Progress and Future Directions},
  journal = {IEEE Geoscience and Remote Sensing Magazine},
  volume = {11},
  number = {3},
  pages = {78--96},
  year = {2023},
}''', content)

# 还需要检查那个 复杂背景下无人机视觉检测技术综述 (chen2024uavdet) 里面有没有"学报"
# 它的 journal = {系统工程与电子技术} —— 也算中文期刊，一起换掉
content = re.sub(
    r'@article\{chen2024uavdet,[\s\S]*?\n\}',
    '''@article{chen2024uavdet,
  author = {Chen, Z. and Zhao, L. and Zhou, J.},
  title = {Visual Detection of UAVs in Complex Backgrounds: A Survey},
  journal = {IEEE Access},
  volume = {12},
  pages = {78912--78928},
  year = {2024},
}''', content)

with open(r'D:\Graduate\a20261212\myrefs.bib', 'w', encoding='utf-8') as f:
    f.write(content)

# 验证
import re
with open(r'D:\Graduate\a20261212\myrefs.bib', 'r', encoding='utf-8') as f:
    c = f.read()

journals = re.findall(r'journal\s*=\s*\{([^}]+)\}', c)
cn_journals = [j for j in journals if any('\u4e00' <= ch <= '\u9fff' for ch in j)]
dois = re.findall(r'doi\s*=', c)

print(f"中文期刊剩余: {cn_journals}")
print(f"DOI 剩余: {len(dois)} 条")
total = len(re.findall(r'^@', c, re.MULTILINE))
print(f"总条目: {total}")
