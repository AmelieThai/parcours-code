(* Consigne : calculer taille, hauteur et somme d'un arbre binaire.
   Encodage préfixe : entier pour un noeud, point pour le vide.
   Exemple : ./exercise 4 2 . . 8 . . affiche
   "taille=3 hauteur=2 somme=14". Sans argument : arbre vide.
   Les valeurs utilisent le type int machine. *)
type arbre = Vide | Noeud of int * arbre * arbre
let rec taille = function
  | Vide -> 0
  | Noeud (_,g,d) -> 1 + taille g + taille d
let rec hauteur = function
  | Vide -> 0
  | Noeud (_,g,d) -> 1 + max (hauteur g) (hauteur d)
let rec somme = function
  | Vide -> 0
  | Noeud (v,g,d) -> v + somme g + somme d
let rec lire = function
  | [] -> invalid_arg "encodage incomplet de l'arbre"
  | "." :: suite -> (Vide,suite)
  | nombre :: suite ->
      let valeur = int_of_string nombre in
      let gauche,suite = lire suite in
      let droite,suite = lire suite in
      (Noeud (valeur,gauche,droite),suite)
let decoder = function
  | [] -> Vide
  | arguments ->
      let arbre,reste = lire arguments in
      if reste <> [] then invalid_arg "arguments après la fin de l'arbre";
      arbre
let () =
  try
    let args = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    let arbre = decoder args in
    Printf.printf "taille=%d hauteur=%d somme=%d\n" (taille arbre) (hauteur arbre) (somme arbre)
  with
  | Failure _ -> prerr_endline "Erreur : noeud entier ou point requis."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2
