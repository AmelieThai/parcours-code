(* Consigne : conserver les nombres pairs dans l'ordre d'entrée.
   Exemple : ./exercise 3 2 -4 7 affiche "2 -4".
   Le reste modulo 2 vaut zéro aussi pour les entiers pairs négatifs. *)

let rec filtrer_pairs = function
  | [] -> []
  | tete :: suite ->
      if tete mod 2 = 0 then tete :: filtrer_pairs suite
      else filtrer_pairs suite

let afficher nombres =
  String.concat " " (List.map string_of_int nombres)

let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    let resultat = filtrer_pairs (List.map int_of_string arguments) in
    print_endline (afficher resultat)
  with Failure _ ->
    prerr_endline "Erreur : chaque argument doit être un entier.";
    exit 2
