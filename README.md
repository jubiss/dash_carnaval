# 🎭 Dashboard de Carnaval de Olinda

Um projeto interativo e informativo para ajudar **turistas e moradores** a planejarem o Carnaval de Olinda.  
O objetivo é centralizar informações sobre **blocos, banheiros, pontos de venda e roteiros personalizados**, tudo em um formato acessível, leve e colaborativo.

---

## 🎯 Objetivo

Criar um **dashboard interativo** que facilite o planejamento e a experiência dos foliões, reunindo dados sobre o Carnaval de Olinda em um só lugar — com foco em **acessibilidade mobile**, **baixo custo** e **atualizações colaborativas**.

---

## 👥 Público-alvo

- Moradores locais  
- Turistas nacionais e estrangeiros  
- Usuários mobile (principal foco) e desktop  

---

## 💡 Funcionalidades Principais

- 📅 **Programação dos blocos** (por dia, horário e localização)  
- 🗺️ **Mapa interativo** com filtros para:
  - Banheiros públicos  
  - Locais para comprar bebidas/comidas  
  - Blocos e pontos de concentração  
- 🧭 **Criação de roteiros personalizados** de blocos por dia  
- ✏️ **Cadastro colaborativo** de novos blocos e locais úteis via formulário conectado ao Google Sheets  

---

## 🧭 Estrutura de Dados

- Base de dados principal: **Google Sheets**  
- Dados inseridos manualmente ou colaborativamente  
- Sem necessidade de dados em tempo real  
- Atualização periódica dos dados exibidos no dashboard  

---

## ⚙️ Stack Recomendada

### 🔹 Streamlit (Python)
> Escolhido por ser gratuito, simples e de fácil deploy.

**Vantagens:**
- Deploy gratuito no [Streamlit Cloud](https://streamlit.io/cloud)  
- Integração direta com Google Sheets (`gspread`, `pandas`)  
- Total liberdade de design e lógica  
- Suporte a mapas interativos (`folium`, `pydeck`)  
- Permite formulários e input de usuários  

**Alternativas:**  
- [Looker Studio](https://lookerstudio.google.com): boa opção para dashboards estáticos, mas com menos interatividade.  
- [Power BI](https://powerbi.microsoft.com): robusto, mas requer licenças pagas para publicação pública.  

---

## 🎨 Estilo Visual

- Layout limpo e moderno  
- Cores inspiradas no Carnaval (azul, amarelo, rosa, verde, branco — usados com moderação)  
- Ícones e ilustrações leves  
- Foco na experiência mobile  

---

## 🔒 Privacidade e Segurança

- Nenhum dado pessoal de usuários será coletado  
- Nenhum rastreamento de localização  
- Sem necessidade de login  
- Dados públicos e colaborativos apenas  

---

## 🧩 Próximos Passos

1. **Definir o layout base:**
   - Painel informativo ou interface estilo aplicativo  
2. **Estruturar a planilha do Google Sheets** (colunas e formatos)  
3. **Criar o wireframe inicial** (protótipo visual do dashboard)  
4. **Desenvolver o MVP no Streamlit** usando dados fictícios  
5. **Conectar o dashboard ao Google Sheets real**

---

## 🧠 Possíveis Extensões Futuras

- Integração com APIs de clima ou transporte  
- Área de avisos em tempo real (chuva, trânsito, segurança)  
- Tradução para inglês e espanhol  
- Evolução para aplicativo web completo (React ou Flutter)

---

## 🧾 Licença

Este projeto é de código aberto e pode ser utilizado livremente para fins educacionais e comunitários.  
Sugestões, melhorias e contribuições são bem-vindas! 🎉

---

**Autor:** José Edivaldo Ferreira Júnior  
**Ano:** 2025  
**Local:** Recife - PE 🇧🇷
