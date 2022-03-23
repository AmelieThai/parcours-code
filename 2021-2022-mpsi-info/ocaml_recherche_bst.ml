(* Consigne : construire un arbre de recherche puis chercher une clé.
   Exemple : ./exercise 3 5 3 7 3 affiche "present=true parcours=3 5 7".
   Le premier argument est la cible ; les autres construisent l'arbre.
   Doublons ignorés ; arbre non équilibré, donc pire cas linéaire. *)
type arbre = Vide | Noeud of int * arbre * arbre
let rec inserer valeur = function
  | Vide -> Noeud (valeur,Vide,Vide)
  | Noeud (cle,gauche,droite) as arbre ->
      if valeur = cle then arbre
      else if valeur < cle then Noeud (cle,inserer valeur gauche,droite)
      else Noeud (cle,gauche,inserer valeur droite)
let rec contient cible = function
  | Vide -> false
  | Noeud (cle,gauche,droite) ->
      cible = cle || (if cible < cle then contient cible gauche else contient cible droite)
let parcours_infixe arbre =
  let rec ajouter arbre suite =
    match arbre with
    | Vide -> suite
    | Noeud (cle,gauche,droite) -> ajouter gauche (cle :: ajouter droite suite)
  in ajouter arbre []
let () =
  try
    if Array.length Sys.argv < 2 then invalid_arg "donner une cible puis les clés à insérer";
    let cible = int_of_string Sys.argv.(1) in
    let args = Array.to_list (Array.sub Sys.argv 2 (Array.length Sys.argv - 2)) in
    let nombres = List.map int_of_string args in
    let arbre = List.fold_left (fun a n -> inserer n a) Vide nombres in
    let parcours = String.concat " " (List.map string_of_int (parcours_infixe arbre)) in
    Printf.printf "present=%b parcours=%s\n" (contient cible arbre) parcours
  with
  | Failure _ -> prerr_endline "Erreur : cible et clés doivent être entières."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2
