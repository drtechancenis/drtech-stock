# Synchro du stock Dr.Tech (toutes les heures)

Ce petit programme lit chaque heure votre stock sur allorepairgestion.fr. Il retire les IMEI et les noms des clients, puis enregistre le résultat dans `stock.json`. La page Boutique de votre site lit ce fichier. Tout tourne gratuitement chez GitHub, et rien n'est à installer sur votre ordinateur.

## Mise en place (environ 10 minutes, une seule fois)

1. **Créez un compte GitHub gratuit** sur https://github.com/signup. Notez votre nom d'utilisateur.

2. **Créez le dépôt :**
   - Cliquez en haut à droite sur **+**, puis **New repository**.
   - Nom : `drtech-stock`.
   - Cochez **Public** : c'est obligatoire pour que votre site puisse lire le fichier.
   - Cliquez sur **Create repository**.

3. **Envoyez les fichiers :**
   - Sur la page du dépôt, cliquez sur **uploading an existing file**.
   - Glissez `sync.py` et `README.md`, puis cliquez sur **Commit changes**.
   - Cliquez ensuite sur **Add file**, puis **Create new file**.
   - Dans le nom du fichier, tapez exactement `.github/workflows/sync-stock.yml`. Les `/` créent les dossiers.
   - Collez le contenu du fichier `sync-stock.yml`, puis cliquez sur **Commit changes**.

4. **Ajoutez le code secret** (il rend les identifiants des téléphones impossibles à retrouver) :
   - Allez dans **Settings**, puis **Secrets and variables**, puis **Actions**, puis **New repository secret**.
   - Nom : `STOCK_SALT`.
   - Valeur : une suite de lettres et de chiffres au hasard, par exemple 30 caractères tapés au hasard.
   - Cliquez sur **Add secret**.

5. **Lancez une première fois :**
   - Ouvrez l'onglet **Actions**. Si GitHub le demande, cliquez sur **I understand… enable them**.
   - Cliquez sur **Synchro du stock Dr.Tech**, puis **Run workflow**, puis **Run workflow**.
   - Au bout d'environ 30 secondes, une coche verte apparaît, et le fichier `stock.json` est dans le dépôt.

6. **Envoyez-moi votre nom d'utilisateur GitHub.** Je l'ajoute dans la page Boutique, à la ligne `MIRROR`. Vous pouvez aussi remplacer vous-même `VOTRE-COMPTE` dans le bloc.

## Bon à savoir

- La synchro passe toutes les heures, à la 7e minute environ. GitHub peut la retarder de quelques minutes, et votre site voit le changement jusqu'à 5 minutes plus tard.
- Pour forcer une mise à jour : onglet **Actions**, puis **Run workflow**.
- Le fichier est public, comme l'est déjà le catalogue de l'ERP. Il ne contient ni IMEI complet (seulement les 5 derniers chiffres, pour retrouver l'appareil) ni nom de client.
- Si un jour le prestataire autorise votre site à lire l'ERP directement, la page Boutique l'utilisera automatiquement, en temps réel. La copie horaire sert alors seulement de secours.
- GitHub vous envoie un e-mail si une synchro échoue. Ce sera par exemple le cas si l'ERP est en panne : la page garde alors le dernier stock connu.
