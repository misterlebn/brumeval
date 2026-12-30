/* ================= V00.16 : des niveaux fixes et arrondis, choisis par Nolan. Le meilleur Echo de chaque equipe est au-dessus des autres =================
   Lazare 30 (33), Mélisande 33 (36), Basiliane 38 ; Ysaline 40 (43), Oriane 43 (46), Leviator 48 ; Odilon 50 (54), Gontran 53 (56), Salamambre 58 ;
   Anselme 61 (65), Sidonie 63 (66), Mammouflon 68, Hérondine 70 ; Évrard 68 (71), Apolline 68 (72), Aubéclore et Vesprit 75.
   Legendaires mineurs : 25, 40, 50, 60, 70 selon la region. Majeurs : 75 a 80, Origong 90. */
const nivT=(k,T)=>Math.max(...T.map(t=>t[1])),nivS=(sp,lv)=>lv;
