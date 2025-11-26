# Solution : MySQL ne se connecte pas au port 3306

## Problème identifié
MySQL démarre mais ne se lie pas au port 3306. Les logs montrent "Server socket created on IP: '::'" (IPv6 uniquement).

## Solution : Configurer MySQL pour écouter sur IPv4

### Étape 1 : Modifier le fichier my.ini

1. Dans XAMPP Control Panel, cliquez sur **"Config"** à côté de MySQL
2. Sélectionnez **"my.ini"**
3. Cherchez la section `[mysqld]`
4. Ajoutez ou modifiez ces lignes :

```ini
[mysqld]
port=3306
bind-address=127.0.0.1
```

**OU** si vous voulez écouter sur toutes les interfaces :

```ini
[mysqld]
port=3306
bind-address=0.0.0.0
```

5. **Sauvegardez** le fichier
6. **Arrêtez** MySQL dans XAMPP
7. **Redémarrez** MySQL dans XAMPP

### Étape 2 : Vérifier que le port est libre

Si le problème persiste, vérifiez si un autre service utilise le port 3306 :

1. Ouvrez PowerShell en tant qu'administrateur
2. Exécutez : `Get-NetTCPConnection -LocalPort 3306`
3. Si quelque chose utilise le port, arrêtez-le

### Étape 3 : Alternative - Utiliser le port 3307

Si le port 3306 est bloqué :

1. Dans `my.ini`, changez : `port=3307`
2. Dans `hospitalisation/settings.py`, changez : `'PORT': '3307'`
3. Redémarrez MySQL

### Étape 4 : Relancer le script

Une fois MySQL configuré et démarré :

```bash
python create_db_direct.py
```



