# Solution pour l'erreur MySQL dans XAMPP

## Problème
MySQL shutdown unexpectedly - Le service MySQL s'arrête de manière inattendue.

## Solutions à essayer (dans l'ordre)

### Solution 1 : Vérifier si le port 3306 est déjà utilisé

1. Ouvrez le XAMPP Control Panel
2. Cliquez sur le bouton "Netstat" (en haut à droite)
3. Cherchez si le port 3306 est utilisé
4. Si oui, arrêtez le service qui l'utilise

### Solution 2 : Vérifier les logs d'erreur

1. Dans XAMPP Control Panel, cliquez sur "Logs" à côté de MySQL
2. Ouvrez le dernier fichier de log (généralement `mysql_error.log`)
3. Cherchez l'erreur spécifique
4. Les erreurs courantes sont :
   - Port déjà utilisé
   - Fichier de données corrompu
   - Problème de permissions

### Solution 3 : Arrêter le service MySQL Windows

1. Appuyez sur `Win + R`
2. Tapez : `services.msc` et appuyez sur Entrée
3. Cherchez "MySQL" dans la liste
4. Si vous trouvez un service MySQL (pas XAMPP), cliquez dessus → Arrêter
5. Redémarrez MySQL dans XAMPP

### Solution 4 : Réinitialiser MySQL dans XAMPP

1. Arrêtez MySQL dans XAMPP (si démarré)
2. Allez dans le dossier XAMPP (généralement `C:\xampp\mysql\data`)
3. Faites une sauvegarde du dossier `mysql` (au cas où)
4. Dans XAMPP, cliquez sur "Config" à côté de MySQL
5. Sélectionnez "my.ini"
6. Vérifiez que le port est bien 3306

### Solution 5 : Utiliser un autre port

Si le port 3306 est bloqué, changez-le :

1. Dans XAMPP, cliquez sur "Config" → "my.ini"
2. Cherchez la ligne : `port=3306`
3. Changez-la en : `port=3307`
4. Sauvegardez
5. Mettez à jour votre configuration Django dans `settings.py` :
   ```python
   'PORT': '3307',
   ```

### Solution 6 : Réinstaller MySQL dans XAMPP

En dernier recours :
1. Arrêtez tous les services XAMPP
2. Désinstallez XAMPP
3. Réinstallez XAMPP
4. Redémarrez votre ordinateur



