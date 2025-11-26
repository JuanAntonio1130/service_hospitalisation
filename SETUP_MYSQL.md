# Configuration MySQL avec SQLTools dans Cursor

## Étape 1 : Installer l'extension SQLTools

1. Dans Cursor, appuyez sur `Ctrl+Shift+X` (ou `Cmd+Shift+X` sur Mac) pour ouvrir les Extensions
2. Recherchez : **"SQLTools"** (par Matheus Teixeira)
3. Cliquez sur **"Install"**
4. Installez aussi **"SQLTools MySQL/MariaDB"** (driver pour MySQL)

## Étape 2 : Configurer la connexion MySQL

1. Appuyez sur `Ctrl+Shift+P` (ou `Cmd+Shift+P` sur Mac)
2. Tapez : `SQLTools: Add New Connection`
3. Sélectionnez **MySQL**
4. Remplissez les informations :
   - **Connection name**: `services_hopital`
   - **Server address**: `localhost`
   - **Port**: `3306`
   - **Database**: `services_hopital` (ou laissez vide pour créer)
   - **Username**: `root`
   - **Password**: (laissez vide si pas de mot de passe)
   - **Connection timeout**: `10000`

## Étape 3 : Vérifier que MySQL fonctionne dans XAMPP

1. Ouvrez le **XAMPP Control Panel**
2. Vérifiez que **MySQL** est démarré (bouton "Start")
3. Si MySQL n'est pas démarré, cliquez sur "Start"

## Étape 4 : Créer la base de données

1. Dans Cursor, ouvrez le fichier `create_database.sql`
2. Cliquez avec le bouton droit dans le fichier SQL
3. Sélectionnez **"SQLTools: Run Selected Query"** ou **"SQLTools: Run Current Query"**
4. Ou utilisez le raccourci : `Ctrl+Shift+E` (ou `Cmd+Shift+E` sur Mac)

## Étape 5 : Vérifier la connexion

1. Dans la barre latérale, cherchez l'icône **SQLTools** (base de données)
2. Cliquez dessus pour voir vos connexions
3. Cliquez sur votre connexion `services_hopital`
4. Vous devriez voir les tables : `salles`, `lits`, `hospitalisations`



