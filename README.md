# Oráculo de Hardware (AI-Powered)

> Um assistente técnico inteligente focado em hardware, refrigeração e compatibilidade de PC, powered by **Google Gemini**.


![Badge Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![Badge Flask](https://img.shields.io/badge/Flask-Web%20Framework-lightgrey?style=for-the-badge&logo=flask)

## Preview

![final](images/final.png)

## Sobre o Projeto

O **Oráculo de Hardware** é uma aplicação web que utiliza a API do Google Gemini (modelos Flash/Pro) para atuar como um especialista sênior em montagem de computadores.

Diferente de chatbots genéricos, ele possui um **System Prompt** calibrado para:
* Identificar gargalos (bottleneck) entre CPU e GPU.
* Recomendar soluções térmicas (Air Cooler vs Water Cooler).
* Validar compatibilidade de peças.
* Responder em tabelas técnicas formatadas.

## Tecnologias Utilizadas

* **Backend:** Python & Flask
* **IA:** Google Gemini API (Modelos `gemini-flash` e `gemini-pro`)
* **Frontend:** HTML5, CSS3 (Tema Dark Neon), JavaScript (Fetch API)
* **Formatação:** Marked.js (Markdown para HTML)

##  Como Rodar Localmente

### Pré-requisitos
* Python instalado.
* Uma chave de API do [Google AI Studio](https://aistudio.google.com/).

### Passo a Passo

1.  **Clone o repositório**
    ```bash
    git clone https://github.com/sirmusashi/oraculo-hardware.git
    cd oraculo-hardware
    ```

2.  **Crie e ative o ambiente virtual**
    ```bash
    # Windows
    python -m venv venv
    source venv/Scripts/activate  # ou .\venv\Scripts\activate no PowerShell
    ```

3.  **Instale as dependências**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure as Variáveis de Ambiente**
    Crie um arquivo `.env` na raiz do projeto e adicione sua chave:
    ```env
    GEMINI_API_KEY=Sua_Chave_Aqui
    ```

5.  **Execute o projeto**
    ```bash
    python app.py
    ```
    Acesse em seu navegador: `http://127.0.0.1:5000`

## Aviso de Segurança

Este projeto utiliza chaves de API. **Nunca suba seu arquivo `.env` para repositórios públicos.** O arquivo `.gitignore` já está configurado para preveni-lo.

---
Desenvolvido por Bruno "Musashi" Duarte  (: