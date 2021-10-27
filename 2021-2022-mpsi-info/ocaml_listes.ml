(* Consigne : calculer la somme d'une liste avec un accumulateur terminal.
   Exemple : ./exercise 2 -1 4 affiche "somme=5 longueur=3".
   Les entiers utilisent le type int machine ; garder de petites amplitudes. *)

let somme nombres =
  let rec accumuler total = function
    | [] -> total
    | tete :: suite -> accumuler (total + tete) suite
  in
  accumuler 0 nombres

let resumer nombres = (somme nombres, List.length nombres)

let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    let nombres = List.map int_of_string arguments in
    let total, longueur = resumer nombres in
    Printf.printf "somme=%d longueur=%d\n" total longueur
  with Failure _ ->
    prerr_endline "Erreur : chaque argument doit être un entier.";
    exit 2
