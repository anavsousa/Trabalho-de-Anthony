# =====================
# Análise de Saúde Mental de Estudantes
# =====================
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs('figs', exist_ok=True)

def save_show(fig, filename, descricao):
    path = os.path.join('figs', filename)
    fig.savefig(path, bbox_inches='tight', dpi=120)
    print(f"[salvo] {path}")
    print(f"\n{descricao}\n")
    plt.show(block=True)
    plt.close(fig)

CSV_PATH = os.path.join('data', 'Student Mental health.csv')
if not os.path.exists(CSV_PATH):
    raise FileNotFoundError(f"Não encontrei {CSV_PATH}. Coloque o arquivo na pasta data/.")
df = pd.read_csv(CSV_PATH)
df.columns = [c.strip().replace(' ', '_').replace('-', '_') for c in df.columns]
# Mapeamento dos nomes reais das colunas do CSV para nomes usados no script
col_map = {
    'Choose_your_gender': 'Gender',
    'What_is_your_course?': 'Course',
    'Your_current_year_of_Study': 'Year_of_Study',
    'What_is_your_CGPA?': 'CGPA',
    'Do_you_have_Depression?': 'Depression',
    'Do_you_have_Anxiety?': 'Anxiety',
    'Do_you_have_Panic_attack?': 'Panic_attack',
    'Did_you_seek_any_specialist_for_a_treatment?': 'Institution_support',
}
for old, new in col_map.items():
    if old in df.columns:
        df[new] = df[old]

# =====================
# Gráficos e Análises
# =====================

# 1. Distribuição de Idade dos Estudantes
if 'Age' in df.columns:
    descricao_1 = "Distribuição de idade dos estudantes. Mostra a faixa etária predominante."
    fig, ax = plt.subplots(figsize=(8,5))
    ax.hist(df['Age'].dropna(), bins=7, color='#4F81BD', edgecolor='white')
    ax.set_title('Distribuição de Idade dos Estudantes', fontsize=16)
    ax.set_xlabel('Idade', fontsize=12)
    ax.set_ylabel('Quantidade de Estudantes', fontsize=12)
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    for i in ax.patches:
        ax.annotate(str(int(i.get_height())), (i.get_x()+i.get_width()/2, i.get_height()), ha='center', va='bottom', fontsize=10)
    save_show(fig, 'dist_idade.png', descricao_1)

# 2. Proporção de Gênero
if 'Gender' in df.columns:
    descricao_2 = "Proporção de gênero entre os estudantes."
    genero = df['Gender'].value_counts()
    fig, ax = plt.subplots(figsize=(6,6))
    cores = ['#FFB347', '#87CEEB', '#C1C1C1', '#A569BD']
    ax.pie(genero, labels=genero.index, autopct='%1.1f%%', startangle=90, colors=cores[:len(genero)])
    ax.set_title('Proporção de Gênero', fontsize=16)
    ax.legend(genero.index, loc='upper right')
    save_show(fig, 'proporcao_genero.png', descricao_2)

# 3. Saúde Mental por Curso
if {'Course','Depression'}.issubset(df.columns):
    descricao_3 = "Proporção de estudantes com depressão por curso."
    cursos = df.groupby('Course')['Depression'].value_counts(normalize=True).unstack().fillna(0)
    fig, ax = plt.subplots(figsize=(12,6))
    cursos.plot(kind='bar', stacked=True, ax=ax, color=['#E74C3C','#3498DB'])
    ax.set_title('Proporção de Depressão por Curso', fontsize=16)
    ax.set_xlabel('Curso', fontsize=12)
    ax.set_ylabel('Proporção', fontsize=12)
    ax.legend(title='Depressão', fontsize=10)
    plt.xticks(rotation=45, ha='right')
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    save_show(fig, 'depressao_por_curso.png', descricao_3)

# 4. Saúde Mental por Ano de Estudo
if {'Year_of_Study','Depression'}.issubset(df.columns):
    descricao_4 = "Proporção de estudantes com depressão por ano de estudo."
    anos = df.groupby('Year_of_Study')['Depression'].value_counts(normalize=True).unstack().fillna(0)
    fig, ax = plt.subplots(figsize=(10,5))
    anos.plot(kind='bar', stacked=True, ax=ax, color=['#E74C3C','#3498DB'])
    ax.set_title('Proporção de Depressão por Ano de Estudo', fontsize=16)
    ax.set_xlabel('Ano de Estudo', fontsize=12)
    ax.set_ylabel('Proporção', fontsize=12)
    ax.legend(title='Depressão', fontsize=10)
    plt.xticks(rotation=0)
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    save_show(fig, 'depressao_por_ano.png', descricao_4)

# 5. Relação entre Apoio Familiar e Saúde Mental
# Não há coluna Family_History no CSV, então este gráfico será pulado

# 6. Correlação entre variáveis numéricas
num_cols = [c for c in df.columns if df[c].dtype.kind in 'fi']
descricao_6 = "Matriz de correlação entre variáveis numéricas. Mostra como idade e outros fatores se relacionam."
if len(num_cols) >= 2:
    corr = df[num_cols].corr()
    fig, ax = plt.subplots(figsize=(7,6))
    im = ax.imshow(corr.values, cmap='coolwarm', vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr.columns)))
    ax.set_yticks(range(len(corr.columns)))
    ax.set_xticklabels(corr.columns, rotation=45, fontsize=11)
    ax.set_yticklabels(corr.columns, fontsize=11)
    ax.set_title('Matriz de Correlação entre Variáveis Numéricas', fontsize=16)
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    for i in range(len(corr.columns)):
        for j in range(len(corr.columns)):
            ax.text(j, i, f'{corr.values[i, j]:.2f}', ha='center', va='center', color='black', fontsize=10)
    save_show(fig, 'correlacao_numericas.png', descricao_6)

print("Apresentação concluída! Todos os gráficos estão salvos em figs/ e exibidos em sequência.")
# 7. Proporção de Ansiedade
if 'Anxiety' in df.columns:
    descricao_7 = "Proporção de estudantes com ansiedade."
    ansiedade = df['Anxiety'].value_counts(normalize=True)
    fig, ax = plt.subplots(figsize=(7,5))
    ansiedade.plot(kind='bar', ax=ax, color=['#F7CA18','#E67E22'])
    ax.set_title('Proporção de Ansiedade entre Estudantes', fontsize=16)
    ax.set_xlabel('Ansiedade', fontsize=12)
    ax.set_ylabel('Proporção', fontsize=12)
    for i in ax.patches:
        ax.annotate(f'{i.get_height():.2f}', (i.get_x()+i.get_width()/2, i.get_height()), ha='center', va='bottom', fontsize=10)
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    save_show(fig, 'proporcao_ansiedade.png', descricao_7)

# 8. Relação entre CGPA e Depressão
if {'CGPA','Depression'}.issubset(df.columns):
    descricao_8 = "Distribuição do CGPA entre estudantes com e sem depressão."
    fig, ax = plt.subplots(figsize=(10,5))
    cores = ['#E74C3C','#3498DB']
    for idx, dep in enumerate(df['Depression'].dropna().unique()):
        subset = df[df['Depression'] == dep]['CGPA'].dropna()
        ax.hist(subset, bins=7, alpha=0.6, label=str(dep), color=cores[idx%2], edgecolor='white')
    ax.set_title('Distribuição do CGPA por Depressão', fontsize=16)
    ax.set_xlabel('CGPA', fontsize=12)
    ax.set_ylabel('Quantidade de Estudantes', fontsize=12)
    ax.legend(title='Depressão', fontsize=10)
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    save_show(fig, 'cgpa_depressao.png', descricao_8)

# 9. Apoio Institucional e Saúde Mental
if {'Depression','Institution_support'}.issubset(df.columns):
    descricao_9 = "Relação entre apoio institucional e depressão."
    apoio = df.groupby('Institution_support')['Depression'].value_counts(normalize=True).unstack().fillna(0)
    fig, ax = plt.subplots(figsize=(8,5))
    apoio.plot(kind='bar', stacked=True, ax=ax, color=['#E74C3C','#3498DB'])
    ax.set_title('Depressão x Apoio Institucional', fontsize=16)
    ax.set_xlabel('Apoio Institucional', fontsize=12)
    ax.set_ylabel('Proporção', fontsize=12)
    ax.legend(title='Depressão', fontsize=10)
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    save_show(fig, 'depressao_apoio_institucional.png', descricao_9)
