# MDG : deux transferts hors échantillon, GDMP et GDM

Deux nouvelles annonces sans clair publié ni système source, retrouvées par proximité de signatures et de chaînes numériques dans les sorties OCR de la première passe. Aucun ajustement de la table MDG conjointe de 1878 ; aucune donnée de ces deux annonces dans son recuit. Les fac-similés ont été vus après l'établissement de la table.

Table gelée : `1=R 2=O 3=S 4=I 5=T 6=A 7=U 8=L 9=N 10=E 30=D 40=M 50=V 60=C 80=H 90=P`. Tokenisation `[1-9]0*` et espaces imprimés conservés comme provenance.

## 7 juillet 1878, GDMP

https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18780707-GDMP.jpg

Imprimé : « G. D. M. P. r. ad. N'as-tu p. reçu mon 9086930782750110, il me tarde b. d. t. rev., tu es touj. ma p. reine, merci. Ecr. enc. long. ici si tu v. q. j. t'a. com. aut. du p. ch. bleu. »

`90 8 6 9 30 7 8 2 7 50 1 10` → `PLANDULOUVRE`.

La projection exacte du groupe chiffré est indépendante et complète. Le reste est du clair abrégé ; la fin « p. ch. bleu » n'est pas développée. La date précède les deux MDG appris.

## 10 mai 1879, GDM

https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790510-GDM.jpg

Transcription provisoire : `96 50 110 10 40561 57 10 3 71 36 9 10 6 3 40 4 19 10 5 106 0 14 3 90235 10 11035 695 10 64 40 10 4024 105 9 10 30 103 103 90 10 110`.

Les espaces ne sont pas lexicaux ; concaténer puis découper sur le zéro terminal, sans modifier un chiffre, donne :

`NAVREEMTARTUESURSANEASMIRNETECRISPOSTERESTANTEAIMEMOIETNEDESESPERE`.

La coupure 106 0 sépare le symbole 60 ; en conservant tous les chiffres on obtient TECRIS. Le milieu après NAVRE reste réservé (notamment EMTAR, SANEASMIRNE). Le dernier passage ECRISPOSTERESTANTEAIMEMOIETNEDESESPERE est exact et suivi. Le sens général du message, inquiétude/retard et demande de correspondance et de ne pas désespérer, est établi sans restituer chaque groupe du milieu.

Les deux témoins sont de véritables transferts hors échantillon, avec des signatures permutées. Ils ne démontrent pas à eux seuls l'identité des correspondants. Deux nouvelles lectures, total 75 avec réserves si registre inchangé ; 295 stricts inchangés.

```tsv
id	famille	statut	lecture_resumee	reserves	origine
18780707-GDMP	MDG/GDM	dechiffree_avec_reserves	N'as-tu pas reçu mon plan du Louvre ? Il me tarde bien de te revoir. Tu es toujours ma petite reine, merci. Écris encore longuement ici si tu veux que je t'aime comme autrefois du p. ch. bleu.	9086930782750110→PLANDULOUVRE exact ; fin abrégée p. ch. bleu réservée, expansion éditoriale.	Transfert gelé de la clé MDG sur fac-similé antérieur et signature différente, non utilisé dans le recuit.
18790510-GDM	MDG/GDM	dechiffree_avec_reserves	Navré […]. […] Écris poste restante. Aime-moi et ne désespère.	NAVREEMTARTUESURSANEASMIRNETECRISPOSTERESTANTEAIMEMOIETNEDESESPERE ; milieu EMTAR...MIRNE réservé. Une coupure imprimée 106 0 a été réunie car elle sépare le symbole 60.	Transfert gelé de la clé MDG sur témoin indépendant sous signature GDM, fac-similé contrôlé.
```
