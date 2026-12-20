/* LES TROIS VOIES DES RETOURS, ET LE SEUL ENDROIT DU DEPOT OU ELLES S'ECRIVENT.

   Trois lignes, tout en bas, et ce sont les seules a changer. Le formulaire de
   retours de dire.html les lit ici ; socle/appairage.js lira window.SERVICE ici
   aussi le jour ou la synchronisation entre appareils sera branchee, et nulle
   part ailleurs.

   Le formulaire prend la premiere qui est posee, dans l'ordre ou elles sont
   decrites. Les autres restent sans effet, et il n'y a rien a defaire pour
   passer de l'une a l'autre.

   -------------------------------------------------------------------------
   window.SERVICE : le relais, quand il sera deploye. Les casiers et les
   retours sont deux routes du meme service, donc son adresse n'a qu'un nom.
   Sans barre oblique finale :
     window.SERVICE = "https://planning-relais.exemple.fr";

   C'est la voie complete : rien ne quitte la chaine qu'on tient, le debit est
   borne par le service lui-meme, et la synchronisation entre appareils devient
   possible. Elle demande un hebergeur. Voir relais/LISEZ-MOI.md.

   -------------------------------------------------------------------------
   window.FORMULAIRE : la cle d'un service de formulaires, qui recoit l'envoi
   et le remet par courriel. Aujourd'hui Web3Forms, 250 envois par mois sans
   rien payer :
     window.FORMULAIRE = "a1b2c3d4-...";

   Cette cle est publique par construction : elle n'ouvre rien, elle designe la
   boite a servir. C'est exactement ce qui la rend meilleure que la voie du
   courrier, car l'adresse de destination, elle, ne figure alors nulle part
   dans la page.

   Ce que cette voie coute : un tiers voit passer le message, et le conserve le
   temps qu'on lui a dit de le conserver. La note du pied du formulaire est
   reecrite pour le dire, parce qu'elle promettait le contraire.

   Ce qu'une cle publique expose, et qui n'est pas rien : qui la lit peut poster
   dans ce formulaire. Il ne lit aucun retour, ne voit pas l'adresse, et ne peut
   rien changer, mais il peut remplir le quota du mois ou faire du bruit dans la
   boite. Le service filtre, le champ piege de la page aide, et la cle se change
   en une minute depuis le tableau de bord si le jour vient. C'est le prix a
   payer pour que l'adresse, elle, ne soit nulle part.

   QUAND ELLE EST POSEE, VIDEZ window.COURRIEL. Sinon l'adresse revient dans la
   page par la porte de derriere : le message d'echec la propose comme repli, et
   le seul gain de cette voie sur la precedente est perdu.

   -------------------------------------------------------------------------
   window.COURRIEL : l'adresse qui recoit les retours quand il n'y a ni relais
   ni service. Le formulaire s'en sert pour preparer un message dans le logiciel
   de courrier de la lectrice. Rien a heberger, rien a payer, et trois choses
   que cela coute, ecrites ici en clair pour que personne ne les apprenne apres
   coup :

     - Le retour ne peut plus etre anonyme : la lectrice ecrit depuis sa propre
       adresse, qui part avec le message. La page le dit avant qu'elle ecrive,
       et cache le champ de contact, qui demanderait deux fois la meme chose.
     - Le site ne peut pas savoir si le message est parti, puisque c'est elle
       qui l'envoie. Il ne le pretend donc pas, et le brouillon reste en place.
     - L'adresse devient publique pour de bon. Elle n'est ecrite dans aucun
       attribut du HTML (le lien est compose au moment du clic), donc les
       moissonneurs qui ne lisent que le HTML ne la voient pas. Ceux qui
       executent le JavaScript, si. Ce n'est pas une protection : c'est la
       mesure exacte de ce qui est fait. Une adresse publiee ne se retire plus
       des listes ou elle sera entree.

   Et une quatrieme chose, qui n'est pas un cout mais une panne, constatee le
   1er novembre 2026 sur le poste meme qui tient ce depot : un « mailto » ne
   mene nulle part quand le systeme n'a pas de logiciel de courrier declare.
   L'affectation echoue sans lever d'erreur, donc le site ne peut meme pas s'en
   apercevoir. C'est pour ce cas-la que le formulaire affiche toujours, apres le
   clic, le message pret a copier. Mais c'est aussi la raison d'etre de
   window.FORMULAIRE : une voie qui part vraiment, depuis n'importe quel poste.

   -------------------------------------------------------------------------
   POURQUOI UN FICHIER ET NON UN GABARIT DANS LA PAGE. La page a porte un
   moment action="ACTION", a substituer au deploiement. Substitue nulle part, il
   serait parti en ligne tel quel : une etudiante aurait ecrit quatre cents
   mots, clique, et les aurait perdus dans un 404. Un gabarit oublie ressemble a
   une adresse ; une chaine vide, non. Ici, vide est un etat que le formulaire
   sait lire, et il n'y a rien a substituer, donc rien a oublier de substituer.
   socle/injecte.py refuse par ailleurs qu'un gabarit non substitue atteigne une
   page publiee, quelle qu'elle soit.

   Ce qui reste secret ne passe jamais par ici : la cle du fournisseur d'envoi
   du relais et le sel des empreintes vivent dans l'environnement du service.
   Voir relais/LISEZ-MOI.md. La cle de window.FORMULAIRE n'est pas un secret,
   c'est le seul jeton de ce fichier qui soit fait pour etre lu.
*/
window.SERVICE = "";
window.FORMULAIRE = "31dfbe47-cf0e-4737-9121-6194f4b75fc2";
window.COURRIEL = "";
