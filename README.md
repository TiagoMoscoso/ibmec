Como rodar no Windows

Abra o terminal (PowerShell ou CMD) e vá até a pasta do projeto:

'''CMD
cd C:\caminho\para\IBMEC
'''

Ative o ambiente virtual existente (Se der erro, rode antes: Set-ExecutionPolicy RemoteSigned -Scope Process):
    
'''CMD
.venv/bin/Activate.ps1
'''

Instale as dependências:
    
'''CMD
pip install -r requirements.txt
'''

Execute o programa:
'''CMD
python main.py
'''

Para desativar o ambiente virtual:
'''CMD
deactivate
'''
