# Análise de Saúde Mental de Estudantes

Este projeto realiza uma análise visual dos dados de saúde mental de estudantes universitários, gerando gráficos claros e explicativos para facilitar a apresentação escolar.

## Objetivo Geral

- Investigar fatores relacionados à saúde mental de estudantes.
- Visualizar padrões de depressão, ansiedade, desempenho acadêmico e apoio institucional.
- Facilitar a compreensão dos resultados por meio de gráficos acessíveis.

## Explicação dos Gráficos

1. **Distribuição de Idade dos Estudantes**
   - Mostra a faixa etária predominante entre os participantes.
   - Termo: *Distribuição* = como os valores de idade se espalham entre os estudantes.

2. **Proporção de Gênero**
   - Exibe a porcentagem de estudantes de cada gênero.
   - Termo: *Proporção* = parte de cada grupo em relação ao total.

3. **Depressão por Curso**
   - Mostra a proporção de estudantes com e sem depressão em cada curso.
   - Termo: *Depressão* = autorrelato de diagnóstico ou sintomas.

4. **Depressão por Ano de Estudo**
   - Compara a proporção de depressão entre diferentes anos acadêmicos.
   - Termo: *Ano de Estudo* = período em que o estudante está na faculdade.

5. **Proporção de Ansiedade**
   - Mostra quantos estudantes relatam ansiedade.
   - Termo: *Ansiedade* = autorrelato de diagnóstico ou sintomas.

6. **Correlação entre Variáveis Numéricas**
   - Matriz que mostra como variáveis como idade e desempenho acadêmico se relacionam.
   - Termo: *Correlação* = grau de relação entre duas variáveis (positivo, negativo ou nenhum).

7. **CGPA por Depressão**
   - Compara o desempenho acadêmico (CGPA) entre estudantes com e sem depressão.
   - Termo: *CGPA* = média ponderada das notas do estudante.

8. **Depressão x Apoio Institucional**
   - Mostra a relação entre apoio institucional e depressão.
   - Termo: *Apoio Institucional* = se o estudante buscou ajuda na instituição.

## Como Executar

1. Crie o ambiente virtual:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
2. Instale as dependências:
   ```powershell
   pip install -r requirements.txt
   ```
3. Execute o script:
   ```powershell
   python src/analise_saude_mental.py
   ```

## Interpretação dos Resultados

- Gráficos coloridos e com legendas facilitam a apresentação.
- Cada gráfico é salvo em `figs/` para uso em slides ou relatórios.
- As análises ajudam a entender o perfil dos estudantes e fatores associados à saúde mental.

## Recomendações para Apresentação

- Explique cada gráfico usando os textos acima.
- Use os termos destacados para mostrar entendimento dos conceitos.
- Relacione os resultados com possíveis ações de apoio aos estudantes.

---

Se precisar de mais explicações ou exemplos, peça ajuda!
