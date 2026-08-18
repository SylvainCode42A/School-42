Skip to content
Navigation Menu
Sign in
chlimous
/
42-born2beroot_guide
Public
42 Guide Born2beroot avec bonus

licence
 Licence GPL-3.0
 76 étoiles 14 fourchettes   Branches  Mots clés  Activité
code
Demandes d'extraction
Actions
Sécurité
Aperçus
climous/42-born2beroot_guide
Nom		
chlimous
chlimous
Corriger les fautes de frappe
f7aa8fc
 · 
2 years ago
image
Mise à jour de README.md
2 years ago
LICENCE
Validation initiale
3 years ago
README.md
Corriger les fautes de frappe
2 years ago
moniteur.sh
Suppression des commandes obsolètes dans monitoring.sh
3 years ago
sujet.pdf
Ajout du sujet
3 years ago
Navigation dans les fichiers du référentiel
README
GPL-3.0 license
Guide Born2beroot 42
Born2beroot

Introduction
Born2beroot aims to introduce you to the world of virtualization and server administration. In this born2beroot guide, I'll lead you step by step through the whole project, from VM creation and OS installation to services installation and rules implementation.

Table of Contents
Virtual Machine Creation
Hypervisor
Choosing the Linux Distribution
Let's begin!
Operating System Installation
Booting up
Partitioning
Setting up SSH
Firewall
sudo and Groups
sudo
Groups
Password Policy
Monitoring Script
Writing the script
Cron Job
Setting up Wordpress
Packages Installation
Firewall and Enabling PHP
Port Forwarding
Database
Putting things together
Additional Service
What to choose?
Setting up Netdata
Signature and Snapshots
Miscellaneous
Virtual Machine Creation
Hypervisor
Firstly, we need a hypervisor to create our virtual machine.

There are two types of hypervisors:

Types 1 (métal nu) : Ceux-ci s'exécutent directement sur le matériel de l'hôte, facilitant ainsi une allocation optimisée des ressources. Les exemples populaires incluent VMWare ESXi, Microsoft Hyper-V et Proxmox. Ils sont utilisés dans les environnements de serveurs.

Types 2 (hébergés): Ils fonctionnent comme une couche supplémentaire au-dessus de votre système d'exploitation existant, simplifiant la gestion et l'accessibilité des machines virtuelles. Vous entendrez souvent parler de Virtualbox et de VMware Workstation. Ils sont utilisés sur les PC.

Pour ce guide born2beroot et conformément aux exigences du projet, nous utiliserons Virtualbox, un hyperviseur open source de type 2.

Choisir la distribution Linux
Vous avez deux options pour votre distribution Linux : Rocky Linux et Debian. Rocky Linux vise à succéder à CentOS, désormais abandonné, en offrant une plate-forme robuste et fiable pour les serveurs. D’autre part, le solide Debian, réputé pour sa stabilité éprouvée, sert également de base à Ubuntu.

Étant donné que vous êtes probablement nouveau dans l’administration système, Debian est un bon choix pour les serveurs et les PC.

Commençons !
Tout d’abord, nous devons obtenir la dernière image ISO de Debian. Vous pouvez l'obtenir auprès de Site officiel de Debian en sélectionnant « amd64 ».

Open up Virtualbox and click "New". Name your virtual machine, choose the downloaded ISO image, and select a storage location for the data. If you're at 42 Paris, consider using an external drive or storing it in your sgoinfre, given that your home directory is limited to 5 GB and sgoinfre to 30 GB. Make sure to check "Skip Unattended Installation" before proceeding to the next step.

Now, let's allocate resources to our virtual machine. I recommend allocating at least 4 GiB of RAM and 2 vCPU cores, though I used 8 GiB of RAM and 8 vCPU cores for better performance.

For storage, 10 GiB should suffice, but I opted for 20 GiB. Check "Pre-allocate Full Size".

Boîte virtuelle

Operating System Installation
Booting up
Now that our virtual machine is ready, the next step is to install the operating system, much like you would on a regular conputer.

Click "Start" on your Virtualbox interface. Select "Install" and then follow the on-screen instructions. The installation process is quite straightforward, especially when compared to more complex distributions like Arch or Gentoo. If you've ever tried installing those, you'll find Debian notably easier.

Debian1

Set the hostname as your login followed by 42, as required by the project guidelines. This is the name of your device on the local network. Skip domain name configuration. Set a password for root. Make a user with your login and set a password for this account.

Debian2

Partitioning
It's time to partition our disk. Select "Guided - use entire disk and set up encrypted LVM" then select "Separate /home, /var and /tmp partitions". This setup is crucial for completing the bonus part of born2beroot.

Set a password. With this, even if the police raid my home, they won't get to my data unless they break my (super weak) password. 🥸

Debian3

Adjust the volume group size in guided partitioning to carve out space for a couple more logical volumes. Head over to "Configure the Logical Volume Manager", and make two logical volumes: srv and var-log. Set them both as "Ext4 journaling file system" and mount them respectively to /srv and /var/log.

Debian4

Avoid scanning for extra installation media. Select the default Debian archive mirror and leave the proxy settings blank. Choose not to participate in the package usage survey. Ensure to install the GRUB loader.

Finally, when it comes to software selection, only select "SSH server" and "standard system utilities". Use space to check/uncheck. And just like that, we're done installing. Give your virtual machine a quick reboot to start exploring the rest of this born2beroot guide.

Debian5

Setting up SSH
We can now log into the server, but what if we want to access it remotely? It's time to set up SSH.

Log in as root and check the SSH service status: systemctl status ssh

The output should show that the SSH service is active and running on the default port 22. Born2beroot requires us to run the SSH server on port 4242. To do this, edit the SSH configuration file located at /etc/ssh/sshd_config. Use your preferred text to open the file. Change Port 22 to Port 4242 and set PermitRootLogin to no. Remember to uncomment the lines after making changes.

Once done, restart SSH with: systemctl restart ssh

ssh1

Next, set up port forwarding in Virtualbox:

Go to your virtual machine's settings, navigate to Network, then Advanced, and finally Port Forwarding. Create a new rule named "SSH". This rule should redirect an available host port to the guest port 4242. At 42 Paris, port 22 is unavailable, so I used port 2222 as host port.

Une fois la redirection de port configurée, Virtualbox écoute les requêtes sur le port 2222 de la machine hôte, puis transmet ces requêtes au port 4242 de la machine invitée. Cela permet un accès SSH à la machine virtuelle depuis le système hôte.

ssh2

Une fois ces étapes terminées, vous devriez maintenant pouvoir vous connecter à votre machine virtuelle via SSH.

Déconnectez-vous de la machine virtuelle : logout

Ensuite, sur votre terminal hôte, tapez :

ssh chlimous@localhost -p 2222 | Connecte l'utilisateur chlimous au localhost machine sur le port 2222 via SSH.

ssh3

Pare-feu
Une fois connecté à SSH, passez à l'utilisateur root en tapant : su -

Pour améliorer la sécurité du serveur, nous allons configurer un pare-feu à l'aide d'UFW (Uncomplicated Firewall). UFW est convivial et efficace pour gérer les règles du pare-feu. Commençons par installer UFW :

apt install ufw| Installer UFW.

ufw default deny incoming| Bloque toutes les requêtes entrantes.

ufw default allow outgoing| Autorise toutes les demandes sortantes.

ufw allow 4242 | Autoriser le trafic entrant sur le port 4242. ceci est crucial pour garantir que vous pouvez toujours accéder à votre serveur via SSH.

ufw enable| Active UFW.

ufw

sudo et groupes
sud
Le programme sudo est un outil crucial pour Linux, permettant aux utilisateurs d'exécuter des commandes avec les privilèges de root (ou d'un autre utilisateur).

Pour installer, tapez : apt install sudo

Maintenant, nous allons ajuster les paramètres sudo. Type visudo pour ouvrir le fichier de configuration.

Ajoutez les lignes suivantes :

Defaults secure_path="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"| Limite les chemins qui peuvent être utilisés par sudo pour exécuter des commandes. Ce paramètre est déjà là et vous pouvez le laisser tel quel.

Defaults requiretty| Nécessite TTY pour utiliser sudo.

Defaults badpass_message="WRONG PASSWORD"| Affiche un message personnalisé lors de l'utilisation d'un mot de passe incorrect avec sudo.

Defaults logfile="/var/log/sudo/sudo.log"| Définit le fichier des journaux d'entrée.

Defaults log_input| Enregistre la saisie.

Defaults log_output| Enregistre la sortie.

Defaults iolog_dir=/var/log/sudo| Définit le répertoire pour enregistrer des journaux de sortie et d'entrée supplémentaires.

Defaults passwd_tries=3| Limite les tentatives de connexion à l'aide de sudo.

sudo1

Groupes
We need to add our user to the user42 and sudo groups as specified in the born2beroot requirements.

groupadd user42 | Adds the user42 group.

usermod -a -G user42,sudo chlimous | Adds the chlimous user to the user42 and sudo groups.

To verify the changes, you can check the /etc/group file: cat /etc/group

Now that your user has been added to the sudo group, he can execute commands using sudo, elevating his permissions to perform administrative tasks.

sudo2

Password Policy
Go to the /etc/login.defs configuration file and modify the following lines:

PASS_MAX_DAYS 30 | Makes the password expire every 30 days.

PASS_MIN_DAYS 2 | Minimum number of days before the modification of a password.

PASS_WARN_AGE 7 | Number of days warning given before a password expires. You can leave it as it is.

Now we need to ensure the policy changes we've made are applied to our current users:

chage -M 30 chlimous | Sets PASS_MAX_DAYS to 30 days for user chlimous.

chage -m 2 chlimous | Sets PASS_MIN_DAYS to 2 days for user chlimous.

Apply these changes for both your user account and the root account.

politique_mot de passe

To strengthten the password policy, we will utilize a module called pwquality:

apt install libpam-pwquality

Then, access /etc/pam.d/common-password configuration file to set the password rules.

Change:

password requisite pam_pwquality.so retry=3

to:

password        requisite                       pam_pwquality.so retry=3 minlen=10 difok=7 maxrepeat=3 dcredit=-1 ucredit=-1 lcredit=-1 reject_username enforce_for_root

Details:

retry | Maximum amount of incorrect attempts.

minlen | Minimum acceptable size for the new password.

difok | Number of characters in the new password that must not be present in the old password. Even with enforce_for_root, this rule doesn't apply to the root user since the old password is not required to change it.

maxrepeat | The maximum number of allowed same consecutive characters in the new password.

dcredit | Minimum number of digits in the new password. (negative value)

ucredit | Minimum number of uppercase characters in the new password. (negative value)

lcredit | Minimum number of lowercase characters in the new password. (negative value)

reject_username | The new password cannot include the username.

enforce_for_root | Applies rules to root.

With the new rules enforced, update the passwords for both your user account and the root account:

passwd chlimous | Changes the password of the chlimous user.

qualité pw

Monitoring Script
Writing the cript
You can check my script, but I will not cover this part. RTFM DYOR 🤓

To make it work, you need bc and sysstat:

apt install bc sysstat

Cron Job
The cron program allows you to run scripts automatically in the background based on a set schedule.

To add a cron job, edit the crontab file as root:

crontab -e | In this file, each line represents a cron job.

*/10 * * * * bash /etc/cron.d/monitoring.sh | wall | Every 10 minutes, cron will execute the monitoring.sh script located in /etc/cron.d and pipe the output to wall.

cron

Setting up Wordpress
With the mandatory part behind us, let's now turn our attention to the bonus.

Packages Installation
To run Wordpress, a web server, a database management system, and PHP are required.

apt install lighttpd | lighttpd, a super light web server.

apt install mariadb-server | MariaDB, a fork of MySQL.

apt install php php-pdo php-mysql php-zip php-gd php-mbstring php-curl php-xml php-pear php-bcmath php-opcache php-json php-cgi | PHP main and additional packages.

Wordpress1

Firewall and Enabling PHP
To enable PHP on the web server, type this command:

lighttpd-enable-mod fastcgi fastcgi-php

Following this, restart the web server to apply the changes with: systemctl restart lighttpd

Also, recall the firewall settings we discussed earlier? Currently, it only permits incoming requests on port 4242. To accommodate HTTP requests, we need to open port 80.

ufw allow http

Wordpress2

Port Forwarding
Once again, we need to set up port forwarding in Virtualbox.

Establish a port forwarding rule that redirects requests from any available port on the host to guest port 80.

Your web server should now be accessible at 127.0.0.1:1672 (replace 1672 with chosen host port).

Wordpress3

Database
Access the mariadb prompt by typing mariadb

Then, type this:

CREATE DATABASE chlimous_db; | Creates the chlimous_db database.

CREATE USER chlimous@localhost; | Creates the user chlimous and restricts his access to connect to the database solely from localhost.

GRANT ALL PRIVILEGES ON chlimous_db.* TO chlimous@localhost; | Gives complete permissions to the user chlimous on the localhost host for all tables in the database chlimous_db.

FLUSH PRIVILEGES; | Updates permissions.

MariaDB

Putting things together
There is one element left to add: Wordpress.

Move to /var/www/html/, the root of your web server. Delete any existing files in this directory: rm *

wget https://wordpress.org/latest.tar.gz | Downloads the latest version of Wordpress.

tar xvf *.tar.gz && rm *.tar.gz | Unpacks the archive and deletes it.

mv wordpress/* . && rm -r wordpress | Moves Wordpress files to the root directory and deletes the empty Wordpress directory.

chown -R www-data:www-data /var/www/html/ | Changes the ownership of the /var/www/html/ directory to www-data. This step is necessary for the web server to function properly.

Wordpress4

Return to 127.0.0.1:1672. You can now access Wordpress, but first, you need to configure database access. The installation process is straightforward: simply select your language, then enter the database name and user credentials. Your website is ready to go.

Wordpress5

Additional service
What to choose?
The possibilities for hosting services are limitless.

Here are a few suggestions to get you started:

Generative AI (Stable Diffusion)
Monitoring (Prometheus)
Data Visualization Tool (Grafana)
Finance (Ghostfolio)
ERP/CRM (Odoo)
Business Intelligence (Metabase)
Collaboration Suite (CryptPad)
Blockchain Node (Bitcoin Core)
Password Manager (Vaultwarden)
Video Downloader (MeTube)
Media Server (Jellyfin)
Game Server (Minecraft)
File Storage (Nextcloud)
Video Streaming (Peertube)
eBook Collection Manager (Calibre)
Music Collection Manager (Lidarr)
Photo Application (PhotoPrism)
Translation (LibreTranslate)
Analytics (Matomo)
Speedtest (LibreSpeed)
Containers Utility (Docker)
Hosting Panel (Cloudron)
Automation (n8n)
Torrents (qBittorrent)
IDE (Visual Studio Code Server)
Social Platform (Revolt)
Chat (Rocket.Chat)
Pastebin (Hastebin)
Flowchart Maker (draw.io)
VPN (WireGuard)
VOIP / Video Conferencing (Jitsi)
Note Taking (Standard Notes)
Git Server (Gitlab)
CMS (Ghost)
Forum (Discourse)
RSS Aggregator (FreshRSS)
Server Dashboard (Organizr)
... and the list goes on.

Setting up Netdata
I opted for Netdata, an open source monitoring service in the vein of Prometheus/Grafana.

apt install netdata

Netdata operates on port 19999, so you'll need to open this port: ufw allow 19999

It is already enabled on startup, you can check it by typing: systemctl is-enabled netdata

Lastly, set up port forwarding from any unused host port to the guest port 19999. By this point, you should be familiar with how it works! I used 1372 as the host port.

You may need to change the IP address to 0.0.0.0 in the etc/netdata/netdata.conf file.

With these settings, Netdata should now be reachable at 127.0.0.1:1372

Données nettes

Signature and Snapshots
Last but not least of this born2beroot guide, you have to generate the hash of your .vdi file. This ensures that your virtual machine remains unchanged between the project's closure and subsequent evaluations.

Tout d’abord, arrêtez votre machine invitée et prenez-en un instantané dans Virtualbox. Cette étape vous permet de revenir à l’état exact capturé dans l’instantané à tout moment, quelles que soient les modifications importantes apportées à votre système par la suite. Assurez-vous d’utiliser cet instantané avant chaque évaluation.

Accédez au répertoire contenant votre machine virtuelle.

sha1sum debian.vdi | Génère le hachage SHA-1 pour le debian.vdi déposer.

Sachez que ce processus peut prendre beaucoup de temps. Plus la taille de votre disque virtuel est grande, plus il faudra de temps pour générer la signature de hachage.

Signature

Divers
En construction

Langues
Coquille
100,0%
Pied de page
© 2026 GitHub, Inc.
Navigation dans le pied de page
Conditions
Confidentialité
Sécurité
état
Communauté
Docs
Contact
Gérer les cookies
Ne partagez pas mes informations personnelles
