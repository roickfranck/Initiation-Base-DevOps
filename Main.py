import os
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class MonServeurHTTP(BaseHTTPRequestHandler):
    def do_GET(self):
        # 1. On vérifie si la requête est bien envoyée sur l'adresse /ping
        if self.path == '/ping':
            # On indique que la requête a réussi (Code HTTP 200 OK)
            self.send_response(200)
            # On précise que le contenu renvoyé est du JSON
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            
            # 2. On récupère les headers (en-têtes) de la requête
            # dict(self.headers) transforme les en-têtes en dictionnaire Python
            headers_dict = dict(self.headers)
            
            # 3. On transforme le dictionnaire en texte au format JSON
            json_response = json.dumps(headers_dict)
            
            # On envoie la réponse au client (le navigateur ou l'application)
            self.wfile.write(json_response.encode('utf-8'))
        else:
            # Si la requête est faite sur une autre page, on renvoie une erreur 404
            self.send_response(404)
            self.end_headers()

def lancer_serveur():
    # Consigne : Lire la variable d'environnement 'PING_LISTEN_PORT'
    # Si elle n'existe pas, on utilise le port 8080 par défaut
    port_str = os.environ.get('PING_LISTEN_PORT', '8080')
    port = int(port_str)
    
    adresse_serveur = ('', port)
    serveur = HTTPServer(adresse_serveur, MonServeurHTTP)
    print(f"Le serveur tourne et écoute sur le port {port}...")
    
    try:
        serveur.serve_forever()
    except KeyboardInterrupt:
        print("\nServeur arrêté.")
        serveur.server_close()

if __name__ == '__main__':
    lancer_serveur()