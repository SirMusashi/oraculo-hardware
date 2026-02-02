from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)


api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

print("🔍 Verificando modelos disponíveis para sua chave...")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ Modelo disponível: {m.name}")
except Exception as e:
    print(f" Erro ao listar modelos: {e}")

def consultar_especialista(pergunta):
    """Função que envia a pergunta para a IA com personalidade de Hardware"""
    try:
        
        model = genai.GenerativeModel('models/gemini-flash-latest')
        prompt = f"""
        Aja como um Técnico Sênior de Hardware e Montagem de Computadores (o "Oráculo").
        Você entende muito de refrigeração, compatibilidade de peças e gargalos (bottleneck).
        
        Responda à seguinte dúvida de forma direta, técnica e em Português do Brasil:
        "{pergunta}"
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Erro ao consultar a IA: {str(e)}. Tente verificar sua chave API."


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/api/perguntar', methods=['POST'])
def perguntar():
    dados = request.get_json()
    pergunta_usuario = dados.get('msg')
    
    if not pergunta_usuario:
        return jsonify({"resposta": "Pergunte algo sobre seu PC!"})

    print(f"Recebendo pergunta: {pergunta_usuario}") 
    
    resposta_ia = consultar_especialista(pergunta_usuario)
    
    return jsonify({"resposta": resposta_ia})

if __name__ == '__main__':
    app.run(debug=True)