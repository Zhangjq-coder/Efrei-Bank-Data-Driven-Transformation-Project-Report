import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# 设置中文字体（使用Windows系统默认的黑体）
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 读取Excel文件
file_path = 'EfreiBank_Project_Data.xlsx'

# 读取所有工作表
excel_file = pd.ExcelFile(file_path)
print("Excel文件中的工作表:", excel_file.sheet_names)

# 读取客户数据
customers_df = pd.read_excel(file_path, sheet_name='Customers')
print("\n客户数据形状:", customers_df.shape)
print("\n客户数据列名:", customers_df.columns.tolist())

# 查看数据基本信息
print("\n=== 客户数据基本信息 ===")
print(customers_df.info())

# 查看流失客户
churn_customers = customers_df[customers_df['Churn_Flag'] == 1]
print(f"\n流失客户数量: {len(churn_customers)}")
print(f"流失率: {len(churn_customers)/len(customers_df)*100:.2f}%")

# 分析流失客户特征
print("\n=== 流失客户特征分析 ===")

# 按客户群体分析
segment_analysis = churn_customers['Segment'].value_counts()
print("\n流失客户按群体分布:")
print(segment_analysis)

# 按年龄分析
churn_customers['Age_Group'] = pd.cut(churn_customers['Age'], 
                                     bins=[0, 30, 40, 50, 60, 100], 
                                     labels=['<30', '30-40', '40-50', '50-60', '>60'])
age_analysis = churn_customers['Age_Group'].value_counts().sort_index()
print("\n流失客户按年龄段分布:")
print(age_analysis)

# 按国家分析
country_analysis = churn_customers['Country'].value_counts()
print("\n流失客户按国家分布:")
print(country_analysis.head(10))

# 按GDPR同意状态分析
gdpr_analysis = churn_customers['GDPR_Consent'].value_counts()
print("\n流失客户按GDPR同意状态分布:")
print(gdpr_analysis)

# 分析加入时间
churn_customers['Join_Date_Formatted'] = pd.to_datetime(churn_customers['Join_Date'], errors='coerce')
churn_customers['Join_Year'] = churn_customers['Join_Date_Formatted'].dt.year
year_analysis = churn_customers['Join_Year'].value_counts().sort_index()
print("\n流失客户按加入年份分布:")
print(year_analysis)

# 保存流失客户列表
churn_customers.to_excel('churn_customers_analysis.xlsx', index=False)
print("\n流失客户分析结果已保存到 churn_customers_analysis.xlsx")

# 生成可视化图表
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# 1. 流失客户按群体分布
axes[0, 0].pie(segment_analysis.values, labels=segment_analysis.index, autopct='%1.1f%%', startangle=90, colors=['#FF9999', '#66B2FF', '#99FF99', '#FFCC99'])
axes[0, 0].set_title('Churned Customers by Segment', fontsize=14, pad=20)

# 2. 流失客户按年龄段分布
axes[0, 1].bar(age_analysis.index, age_analysis.values, color='skyblue', edgecolor='black', alpha=0.8)
axes[0, 1].set_title('Churned Customers by Age Group', fontsize=14, pad=20)
axes[0, 1].set_xlabel('Age Group', fontsize=12, labelpad=10)
axes[0, 1].set_ylabel('Number of Customers', fontsize=12, labelpad=10)
axes[0, 1].tick_params(axis='both', labelsize=10)
for i, v in enumerate(age_analysis.values):
    axes[0, 1].text(i, v + 0.5, str(v), ha='center', fontsize=10)

# 3. 流失客户按国家分布（前5个国家）
top_countries = country_analysis.head(5)
axes[1, 0].barh(top_countries.index, top_countries.values, color='lightgreen', edgecolor='black', alpha=0.8)
axes[1, 0].set_title('Churned Customers by Country (Top 5)', fontsize=14, pad=20)
axes[1, 0].set_xlabel('Number of Customers', fontsize=12, labelpad=10)
axes[1, 0].tick_params(axis='both', labelsize=10)
for i, v in enumerate(top_countries.values):
    axes[1, 0].text(v + 0.5, i, str(v), va='center', fontsize=10)

# 4. 流失客户按加入年份分布
axes[1, 1].plot(year_analysis.index, year_analysis.values, marker='o', linewidth=2, markersize=8, color='blue', alpha=0.8)
axes[1, 1].set_title('Churned Customers by Join Year', fontsize=14, pad=20)
axes[1, 1].set_xlabel('Join Year', fontsize=12, labelpad=10)
axes[1, 1].set_ylabel('Number of Customers', fontsize=12, labelpad=10)
axes[1, 1].tick_params(axis='both', labelsize=10)
axes[1, 1].grid(True, alpha=0.3, linestyle='--')
for x, y in zip(year_analysis.index, year_analysis.values):
    axes[1, 1].text(x, y + 0.5, str(y), ha='center', fontsize=10)

plt.tight_layout()
plt.savefig('churn_analysis_charts.png', dpi=300, bbox_inches='tight')
plt.close()

print("流失分析图表已保存到 churn_analysis_charts.png")

# 生成流失风险客户的保留策略建议
print("\n=== 流失风险客户保留策略建议 ===")

# 基于分析结果生成建议
recommendations = []

# 按群体的建议
for segment, count in segment_analysis.items():
    if segment == 'Youth':
        recommendations.append(f"- 青年客户群体({count}人): 提供数字化服务体验、移动银行APP优化、个性化理财建议")
    elif segment == 'Mass':
        recommendations.append(f"- 大众客户群体({count}人): 简化流程、降低费用、提供基础金融教育")
    elif segment == 'Affluent':
        recommendations.append(f"- 富裕客户群体({count}人): 提供专属客户经理、高端理财服务、定制化产品")
    elif segment == 'Senior':
        recommendations.append(f"- 老年客户群体({count}人): 提供线下服务支持、简化界面、金融防诈骗教育")

# 按年龄段的建议
for age_group, count in age_analysis.items():
    if age_group == '<30':
        recommendations.append(f"- 30岁以下客户({count}人): 社交化金融服务、移动优先、游戏化理财")
    elif age_group == '30-40':
        recommendations.append(f"- 30-40岁客户({count}人): 家庭理财规划、房贷车贷服务、教育基金")
    elif age_group == '40-50':
        recommendations.append(f"- 40-50岁客户({count}人): 退休规划、投资组合优化、保险保障")
    elif age_group == '50-60':
        recommendations.append(f"- 50-60岁客户({count}人): 退休准备、医疗保障、资产传承")
    elif age_group == '>60':
        recommendations.append(f"- 60岁以上客户({count}人): 养老金融、健康管理、简单易用的服务")

# 按GDPR状态的建议
for gdpr_status, count in gdpr_analysis.items():
    if gdpr_status == 'Opt-out':
        recommendations.append(f"- 未同意GDPR客户({count}人): 提供明确的隐私保护承诺、个性化服务说明")
    elif gdpr_status == 'Opt-in':
        recommendations.append(f"- 已同意GDPR客户({count}人): 利用数据提供更精准的个性化服务")

# 保存建议
with open('customer_retention_strategies.txt', 'w', encoding='utf-8') as f:
    f.write("Efrei Bank 流失客户保留策略建议\n")
    f.write("="*50 + "\n\n")
    f.write(f"分析日期: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write(f"流失客户总数: {len(churn_customers)}\n")
    f.write(f"总体流失率: {len(churn_customers)/len(customers_df)*100:.2f}%\n\n")
    
    f.write("一、流失客户特征分析\n")
    f.write("1. 客户群体分布:\n")
    for segment, count in segment_analysis.items():
        f.write(f"   - {segment}: {count}人 ({count/len(churn_customers)*100:.1f}%)\n")
    
    f.write("\n2. 年龄段分布:\n")
    for age_group, count in age_analysis.items():
        f.write(f"   - {age_group}: {count}人 ({count/len(churn_customers)*100:.1f}%)\n")
    
    f.write("\n3. 国家分布(前5名):\n")
    for country, count in top_countries.items():
        f.write(f"   - {country}: {count}人 ({count/len(churn_customers)*100:.1f}%)\n")
    
    f.write("\n4. GDPR同意状态:\n")
    for gdpr_status, count in gdpr_analysis.items():
        f.write(f"   - {gdpr_status}: {count}人 ({count/len(churn_customers)*100:.1f}%)\n")
    
    f.write("\n二、针对性保留策略建议\n")
    for rec in recommendations:
        f.write(f"{rec}\n")
    
    f.write("\n三、具体行动计划\n")
    f.write("1. 优先级划分:\n")
    f.write("   - 高优先级: 青年客户和富裕客户群体\n")
    f.write("   - 中优先级: 大众客户群体\n")
    f.write("   - 低优先级: 老年客户群体\n")
    
    f.write("\n2. 执行时间表:\n")
    f.write("   - 第1-2周: 数据分析和策略制定\n")
    f.write("   - 第3-4周: 试点项目启动\n")
    f.write("   - 第2-3个月: 全面推广\n")
    f.write("   - 第4个月: 效果评估和优化\n")
    
    f.write("\n3. 预期效果:\n")
    f.write("   - 目标: 降低流失率15%\n")
    f.write("   - 关键指标: 客户留存率、满意度评分、产品使用率\n")

print("客户保留策略建议已保存到 customer_retention_strategies.txt")
print("分析完成！")