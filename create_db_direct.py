#!/usr/bin/env python
"""
Script pour créer la base de données directement via PyMySQL
Contourne les problèmes de XAMPP
"""
import pymysql
import sys

# Configuration de connexion
config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': '',  # Laissez vide si pas de mot de passe
    'charset': 'utf8mb4'
}

# Script SQL pour créer la base et les tables
sql_script = """
CREATE DATABASE IF NOT EXISTS services_hopital CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;

USE services_hopital;

CREATE TABLE IF NOT EXISTS `salles` (
  `id_salle` int(11) NOT NULL AUTO_INCREMENT,
  `nom_salle` varchar(100) DEFAULT NULL,
  `type_salle` varchar(50) DEFAULT NULL,
  `id_service` int(11) DEFAULT NULL,
  PRIMARY KEY (`id_salle`),
  KEY `id_service` (`id_service`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

CREATE TABLE IF NOT EXISTS `lits` (
  `id_lit` int(11) NOT NULL AUTO_INCREMENT,
  `numero_lit` varchar(10) DEFAULT NULL,
  `id_salle` int(11) DEFAULT NULL,
  `disponible` tinyint(1) DEFAULT 1,
  PRIMARY KEY (`id_lit`),
  KEY `id_salle` (`id_salle`),
  CONSTRAINT `lits_ibfk_1` FOREIGN KEY (`id_salle`) REFERENCES `salles` (`id_salle`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

CREATE TABLE IF NOT EXISTS `hospitalisations` (
  `id_hosp` int(11) NOT NULL AUTO_INCREMENT,
  `id_patient` int(11) DEFAULT NULL,
  `id_lit` int(11) DEFAULT NULL,
  `date_entree` date DEFAULT NULL,
  `date_sortie` date DEFAULT NULL,
  `diagnostic` text DEFAULT NULL,
  `statut` enum('En cours','Clôturée') DEFAULT 'En cours',
  PRIMARY KEY (`id_hosp`),
  KEY `id_patient` (`id_patient`),
  KEY `id_lit` (`id_lit`),
  CONSTRAINT `hospitalisations_ibfk_1` FOREIGN KEY (`id_lit`) REFERENCES `lits` (`id_lit`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
"""

def create_database():
    """Crée la base de données et les tables"""
    try:
        print("Connexion a MySQL...")
        # Connexion sans spécifier de base de données
        connection = pymysql.connect(**config)
        print("Connexion reussie!")
        
        with connection.cursor() as cursor:
            print("\nExecution du script SQL...")
            # Exécuter chaque commande SQL séparément
            commands = [cmd.strip() for cmd in sql_script.split(';') if cmd.strip()]
            
            for i, command in enumerate(commands, 1):
                if command:
                    try:
                        cursor.execute(command)
                        connection.commit()
                        if 'CREATE DATABASE' in command.upper():
                            print(f"  [OK] Base de donnees creee")
                        elif 'USE' in command.upper():
                            print(f"  [OK] Base de donnees selectionnee")
                        elif 'CREATE TABLE' in command.upper():
                            table_name = command.split('`')[1] if '`' in command else "table"
                            print(f"  [OK] Table '{table_name}' creee")
                    except Exception as e:
                        if "already exists" not in str(e).lower():
                            print(f"  [WARNING] {command[:50]}... : {e}")
            
            # Vérifier les tables créées
            print("\nVerification des tables...")
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            print(f"  [OK] Tables trouvees: {len(tables)}")
            for table in tables:
                print(f"     - {table[0]}")
        
        connection.close()
        print("\n[SUCCESS] Base de donnees creee avec succes!")
        return True
        
    except pymysql.Error as e:
        print(f"\n[ERREUR] Erreur MySQL: {e}")
        print("\nVerifications:")
        print("   1. MySQL est-il demarre dans XAMPP?")
        print("   2. Le port 3306 est-il libre?")
        print("   3. Les identifiants sont-ils corrects?")
        return False
    except Exception as e:
        print(f"\n[ERREUR] Erreur: {e}")
        return False

if __name__ == '__main__':
    print("=" * 50)
    print("Création de la base de données services_hopital")
    print("=" * 50)
    
    success = create_database()
    
    if success:
        print("\n[OK] Vous pouvez maintenant:")
        print("   1. Creer les migrations Django: python manage.py makemigrations")
        print("   2. Appliquer les migrations: python manage.py migrate")
        print("   3. Lancer le serveur: python manage.py runserver 8001")
    else:
        print("\n[ECHEC] Echec de la creation. Verifiez les erreurs ci-dessus.")
        sys.exit(1)

