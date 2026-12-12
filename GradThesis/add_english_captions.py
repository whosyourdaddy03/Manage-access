import re, os

# 中文标题 -> 英文标题 映射表（按原顺序）
translations = {
    # chap2
    '\\textcolor{black}{数据集}有效标注框的尺度与占画幅统计': 'Scale statistics of annotated boxes and their frame occupancy',

    # chap3
    '距离威胁分级及界面表现': 'Distance threat levels and interface indicators',
    '多源输入、目标处理与界面输出的数据流': 'Data flow of multi-source input, target processing and interface output',
    '由仿真评测记录生成的角度误差双联分析视图（历史配置）': 'Paired angle-error analysis view from simulation evaluation records (historical configuration)',
    '功能测试项及结果': 'Functional test items and results',
    '性能测试结果': 'Performance test results',
    '稳定性测试项及结果': 'Stability test items and results',
    '异常处理测试项及结果': 'Exception handling test items and results',

    # chap4
    '不同目标情况下的三态转换触发条件': 'Trigger conditions for three-state transitions under different target scenarios',
    '三态跟踪、定位与遮挡处理的主要参数': 'Key parameters of three-state tracking, localization and occlusion handling',
    '三态目标跟踪、单目定位与遮挡处理': 'Three-state target tracking, monocular localization and occlusion handling',
    '集成平台中的目标状态、距离与方位显示': 'Target state, distance and azimuth display on the integrated platform',
    '仿真系统跟踪定位结果（2818帧，约87\\,s）': 'Simulation tracking and localization results (2818 frames, approx. 87\\,s)',
    '仿真系统的角度误差双联分析视图': 'Paired angle-error analysis view of the simulation system',
    '实拍视频的距离滤波对比': 'Distance filtering comparison on real-captured video',
    '正常录像与遮挡场景的状态测试结果': 'State transition test results for normal recording and occlusion scenarios',
    '实拍视频的未来轨迹预测对比': 'Future trajectory prediction comparison on real-captured video',
    '继续跟踪所需置信度对跟踪结果的影响': 'Effect of confidence threshold for continued tracking on tracking results',
    '等效尺寸设置对测距结果的影响': 'Effect of equivalent size settings on ranging results',

    # chap5
    '协同检测网络结构': 'Structure of the collaborative detection network',
    '仿真失效分析与距离分层采样设计': 'Simulation failure analysis and distance-stratified sampling design',
    '\\textcolor{black}{公开数据集}检测模型训练配置': 'Detection model training configuration on the public dataset',
    '组合改进模型构建与公开数据训练': 'Construction of the combined improved model and training on the public dataset',
    '\\textcolor{black}{组合改进模型在公开数据集上的训练过程曲线}': 'Training curves of the combined improved model on the public dataset',
    '仿真微调训练配置': 'Simulation fine-tuning training configuration',
    '仿真样本自动标注与适度微调': 'Automatic simulation sample annotation and moderate fine-tuning',
    '基线与协同模型的典型检测样本对比（绿框为无人机检测结果）': 'Comparison of representative detection samples between baseline and collaborative models (green boxes indicate UAV detections)',
    '基线与协同模型的典型检测样本对比（续；绿框为无人机检测结果）': 'Comparison of representative detection samples between baseline and collaborative models (continued; green boxes indicate UAV detections)',
    '检测模型消融实验结果（\\textcolor{black}{公开数据集}验证集，输入尺寸为$640\\times640$）': 'Detection model ablation results (public dataset validation set, input size $640\\times640$)',
    '\\textcolor{black}{组合改进模型在公开数据集验证集上的}精确率—召回率曲线': 'Precision-recall curves of the combined improved model on the public dataset validation set',
    '\\textcolor{black}{组合改进模型在公开数据集验证集上的归一化混淆矩阵}': 'Normalized confusion matrix of the combined improved model on the public dataset validation set',
    '仿真微调前后仿真检测结果': 'Simulation detection results before and after fine-tuning',
    '仿真微调前后检测死区现象对比': 'Comparison of the detection dead-zone phenomenon before and after fine-tuning',
    '微调后仿真角度误差分析': 'Simulation angle-error analysis after fine-tuning',
    '微调前后逐距离样本数与检出率': 'Sample counts and detection rates by distance bin before and after fine-tuning',
}

# 目标目录
base = r'D:\Graduate\a20261212\contents'
files = ['chap2.tex', 'chap3.tex', 'chap4.tex', 'chap5.tex']

for fname in files:
    path = os.path.join(base, fname)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 匹配 \caption{...} 行（不含已有的 \caption[]）
    pattern = re.compile(r'^(\\caption\{(.*?)\})$\s*$', re.MULTILINE | re.DOTALL)

    def replacer(m):
        full = m.group(0)  # 完整行含换行
        caption_body = m.group(2)  # caption 内容
        # 找对应的英文翻译
        if caption_body in translations:
            eng = translations[caption_body]
            line_content = m.group(1)  # \caption{...} 部分
            return line_content + '\n\\caption[]{' + eng + '}'
        else:
            print(f"WARNING: No translation for caption in {fname}: {caption_body[:80]}")
            return full

    new_content = pattern.sub(replacer, content)

    if new_content != content:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        changed = content.count('\\caption{') - new_content.count('\\caption[]{')  # rough check
        print(f"OK: {fname} updated")
    else:
        print(f"SKIP: {fname} no changes")

print("Done.")
