\* FantasyCricketIdealTeam *\
Maximize
OBJ: 19.1186770036 Player_A_Deep + 18.0313132476 Player_A_Mandal
 + 23.164029524 Player_A_Rahane + 13.0270607754 Player_A_Rawat
 + 17.1398183673 Player_A_Rayudu + 30.7159504547 Player_A_Singh
 + 17.3791513797 Player_B_Stokes + 16.9403325016 Player_B_Varma
 + 16.3281320012 Player_D_Chahar + 15.7518838998 Player_D_Conway
 + 13.1157629099 Player_D_Karthik + 16.3047386534 Player_D_Pretorius
 + 13.6760658839 Player_D_Wiley + 16.5488129777 Player_F_Allen
 + 15.9829530441 Player_F_du_Plessis + 20.5150280639 Player_G_Maxwell
 + 12.443591663 Player_H_Patel + 30.8895092453 Player_H_Sharma
 + 13.4276015174 Player_J_Hazlewood + 11.5592380445 Player_K_Sharma
 + 20.2334714282 Player_M_Ali + 16.2016876164 Player_M_Bhandage
 + 13.7148135096 Player_M_Bracewell + 13.0038341518 Player_M_Choudhary
 + 21.3799951489 Player_M_Dhoni + 12.8392633601 Player_M_Lomror
 + 15.6267372862 Player_M_Pathirana + 13.1539147739 Player_M_Santner
 + 14.9326623802 Player_M_Siraj + 14.4844361033 Player_M_Theekshana
 + 11.9570754444 Player_N_Sindhu + 17.7217383497 Player_P_Solanki
 + 29.3130216968 Player_R_Gaikwad + 20.1682554708 Player_R_Hangargekar
 + 11.6255807911 Player_R_Jadeja + 13.7457005836 Player_R_Kumar
 + 16.6453712905 Player_S_Ahmed + 19.3442524223 Player_S_Dube
 + 13.1926587511 Player_S_Kaul + 15.4736299565 Player_S_Magala
 + 16.6718403805 Player_S_Prabhudessai + 15.3173892033 Player_S_Rasheed
 + 19.1332206853 Player_S_Senapati + 15.8391915596 Player_S_Singh
 + 14.7505871725 Player_S_Yadav + 18.2218877385 Player_T_Deshpande
 + 22.6155462225 Player_V_Kohli + 17.3738696779 Player_V_Vijaykumar
 + 14.7672223779 Player_W_Hasaranga + 21.4260900488 Player_W_Parnell
Subject To
MAX_ALLROUNDERS_CONSTRAINT: Player_A_Mandal + Player_B_Stokes
 + Player_D_Pretorius + Player_G_Maxwell + Player_M_Ali + Player_M_Bhandage
 + Player_M_Bracewell + Player_M_Santner + Player_N_Sindhu + Player_R_Jadeja
 + Player_S_Ahmed + Player_W_Hasaranga <= 3
MAX_BATSMEN_CONSTRAINT: Player_A_Rahane + Player_A_Rayudu
 + Player_F_du_Plessis + Player_M_Lomror + Player_R_Gaikwad + Player_S_Dube
 + Player_S_Prabhudessai + Player_S_Rasheed + Player_S_Senapati
 + Player_V_Kohli <= 5
MAX_BOWLERS_CONSTRAINT: Player_A_Deep + 2 Player_A_Singh + Player_B_Varma
 + Player_D_Chahar + Player_D_Wiley + Player_H_Patel + Player_H_Sharma
 + Player_J_Hazlewood + Player_K_Sharma + Player_M_Choudhary
 + Player_M_Pathirana + Player_M_Siraj + Player_M_Theekshana
 + Player_P_Solanki + Player_R_Hangargekar + Player_R_Kumar + Player_S_Kaul
 + Player_S_Magala + Player_S_Singh + Player_S_Yadav + Player_T_Deshpande
 + Player_V_Vijaykumar + Player_W_Parnell <= 5
MAX_CREDITS_CONSTRAINT: 6.5 Player_A_Deep + 5.5 Player_A_Mandal
 + 7 Player_A_Rahane + 6 Player_A_Rawat + 7.5 Player_A_Rayudu
 + 10 Player_A_Singh + 9 Player_B_Stokes + 4.5 Player_B_Varma
 + 8.5 Player_D_Chahar + 8.5 Player_D_Conway + 7.5 Player_D_Karthik
 + 7 Player_D_Pretorius + 7.5 Player_D_Wiley + 7 Player_F_Allen
 + 9 Player_F_du_Plessis + 9 Player_G_Maxwell + 8.5 Player_H_Patel
 + 4.5 Player_H_Sharma + 8 Player_J_Hazlewood + 6.5 Player_K_Sharma
 + 8.5 Player_M_Ali + 5 Player_M_Bhandage + 7.5 Player_M_Bracewell
 + 7 Player_M_Choudhary + 7.5 Player_M_Dhoni + 6 Player_M_Lomror
 + 5 Player_M_Pathirana + 6.5 Player_M_Santner + 8.5 Player_M_Siraj
 + 8 Player_M_Theekshana + 5.5 Player_N_Sindhu + 6 Player_P_Solanki
 + 8.5 Player_R_Gaikwad + 5.5 Player_R_Hangargekar + 9 Player_R_Jadeja
 + 5 Player_R_Kumar + 7 Player_S_Ahmed + 7 Player_S_Dube + 6.5 Player_S_Kaul
 + 6 Player_S_Magala + 6.5 Player_S_Prabhudessai + 5 Player_S_Rasheed
 + 5.5 Player_S_Senapati + 6 Player_S_Singh + 5.5 Player_S_Yadav
 + 6 Player_T_Deshpande + 9 Player_V_Kohli + 5.5 Player_V_Vijaykumar
 + 8.5 Player_W_Hasaranga + 7 Player_W_Parnell <= 100
MAX_KEEPERS_CONSTRAINT: Player_A_Rawat + Player_D_Conway + Player_D_Karthik
 + Player_F_Allen + Player_M_Dhoni <= 2
MAX_PLAYERS_CONSTRAINT: Player_A_Deep + Player_A_Mandal + Player_A_Rahane
 + Player_A_Rawat + Player_A_Rayudu + 2 Player_A_Singh + Player_B_Stokes
 + Player_B_Varma + Player_D_Chahar + Player_D_Conway + Player_D_Karthik
 + Player_D_Pretorius + Player_D_Wiley + Player_F_Allen + Player_F_du_Plessis
 + Player_G_Maxwell + Player_H_Patel + Player_H_Sharma + Player_J_Hazlewood
 + Player_K_Sharma + Player_M_Ali + Player_M_Bhandage + Player_M_Bracewell
 + Player_M_Choudhary + Player_M_Dhoni + Player_M_Lomror + Player_M_Pathirana
 + Player_M_Santner + Player_M_Siraj + Player_M_Theekshana + Player_N_Sindhu
 + Player_P_Solanki + Player_R_Gaikwad + Player_R_Hangargekar
 + Player_R_Jadeja + Player_R_Kumar + Player_S_Ahmed + Player_S_Dube
 + Player_S_Kaul + Player_S_Magala + Player_S_Prabhudessai + Player_S_Rasheed
 + Player_S_Senapati + Player_S_Singh + Player_S_Yadav + Player_T_Deshpande
 + Player_V_Kohli + Player_V_Vijaykumar + Player_W_Hasaranga
 + Player_W_Parnell = 11
MAX_PLAYER_TEAM_1_CONSTRAINT: Player_A_Deep + Player_A_Rawat
 + 2 Player_A_Singh + Player_D_Karthik + Player_D_Wiley + Player_F_Allen
 + Player_F_du_Plessis + Player_G_Maxwell + Player_H_Patel + Player_H_Sharma
 + Player_J_Hazlewood + Player_K_Sharma + Player_M_Bhandage
 + Player_M_Bracewell + Player_M_Lomror + Player_M_Siraj + Player_R_Kumar
 + Player_S_Ahmed + Player_S_Kaul + Player_S_Prabhudessai + Player_S_Yadav
 + Player_V_Kohli + Player_V_Vijaykumar + Player_W_Hasaranga
 + Player_W_Parnell <= 7
MAX_PLAYER_TEAM_2_CONSTRAINT: Player_A_Mandal + Player_A_Rahane
 + Player_A_Rayudu + 2 Player_A_Singh + Player_B_Stokes + Player_B_Varma
 + Player_D_Chahar + Player_D_Conway + Player_D_Pretorius + Player_M_Ali
 + Player_M_Choudhary + Player_M_Dhoni + Player_M_Pathirana + Player_M_Santner
 + Player_M_Theekshana + Player_N_Sindhu + Player_P_Solanki + Player_R_Gaikwad
 + Player_R_Hangargekar + Player_R_Jadeja + Player_S_Dube + Player_S_Magala
 + Player_S_Rasheed + Player_S_Senapati + Player_S_Singh + Player_T_Deshpande
 <= 7
Binaries
Player_A_Deep
Player_A_Mandal
Player_A_Rahane
Player_A_Rawat
Player_A_Rayudu
Player_A_Singh
Player_B_Stokes
Player_B_Varma
Player_D_Chahar
Player_D_Conway
Player_D_Karthik
Player_D_Pretorius
Player_D_Wiley
Player_F_Allen
Player_F_du_Plessis
Player_G_Maxwell
Player_H_Patel
Player_H_Sharma
Player_J_Hazlewood
Player_K_Sharma
Player_M_Ali
Player_M_Bhandage
Player_M_Bracewell
Player_M_Choudhary
Player_M_Dhoni
Player_M_Lomror
Player_M_Pathirana
Player_M_Santner
Player_M_Siraj
Player_M_Theekshana
Player_N_Sindhu
Player_P_Solanki
Player_R_Gaikwad
Player_R_Hangargekar
Player_R_Jadeja
Player_R_Kumar
Player_S_Ahmed
Player_S_Dube
Player_S_Kaul
Player_S_Magala
Player_S_Prabhudessai
Player_S_Rasheed
Player_S_Senapati
Player_S_Singh
Player_S_Yadav
Player_T_Deshpande
Player_V_Kohli
Player_V_Vijaykumar
Player_W_Hasaranga
Player_W_Parnell
End
