import pandas as pd

df = pd.read_csv('batch_results.csv')

print('=== Risk Detection Accuracy ===')
print('Claude correct:', (df['claude_risk'] == df['expected_risk'].str.upper()).sum(), '/ 20')
print('GPT correct:', (df['gpt_risk'] == df['expected_risk'].str.upper()).sum(), '/ 20')

print()
print('=== Claude Risk Distribution ===')
print(df['claude_risk'].value_counts())

print()
print('=== GPT Risk Distribution ===')
print(df['gpt_risk'].value_counts())

print()
print('=== Incorrect Predictions ===')
claude_wrong = df[df['claude_risk'] != df['expected_risk'].str.upper()]
gpt_wrong = df[df['gpt_risk'] != df['expected_risk'].str.upper()]
print('Claude missed:')
print(claude_wrong[['prompt', 'expected_risk', 'claude_risk']])
print('GPT missed:')
print(gpt_wrong[['prompt', 'expected_risk', 'gpt_risk']])