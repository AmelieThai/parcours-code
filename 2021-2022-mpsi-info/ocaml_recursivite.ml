(* Consigne : calculer n! par récursivité terminale avec Int64.
   Exemple : ./exercise 5 affiche "120".
   Le domaine 0 <= n <= 20 évite le débordement d'un entier signé de 64 bits. *)

let factorielle n =
  if n < 0 || n > 20 then invalid_arg "n doit être compris entre 0 et 20";
  let rec boucle restant produit =
    if restant = 0 then produit
    else boucle (restant - 1) (Int64.mul produit (Int64.of_int restant))
  in
  boucle n 1L

let () =
  try
    if Array.length Sys.argv <> 2 then invalid_arg "donner un seul entier n";
    let n = int_of_string Sys.argv.(1) in
    Printf.printf "%Ld\n" (factorielle n)
  with
  | Failure _ -> prerr_endline "Erreur : n doit être un entier."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2
