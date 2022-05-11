(* Consigne : minimiser le nombre de pièces pour une somme entière.
   Exemple : ./exercise 6 1 3 4 affiche "minimum=2".
   Premier argument : somme ; autres : valeurs des pièces disponibles sans limite.
   None signifie impossible. Somme bornée à 1 000 000 pour limiter la mémoire. *)
let minimum_pieces somme pieces =
  if somme < 0 || somme > 1_000_000 then invalid_arg "la somme doit être comprise entre 0 et 1000000";
  List.iter (fun p -> if p <= 0 then invalid_arg "pièces strictement positives requises") pieces;
  let infini = somme + 1 in
  let cout = Array.make (somme+1) infini in
  cout.(0) <- 0;
  for montant = 1 to somme do
    List.iter (fun piece ->
      if piece <= montant then
        cout.(montant) <- min cout.(montant) (cout.(montant-piece)+1)) pieces
  done;
  if cout.(somme) = infini then None else Some cout.(somme)
let () =
  try
    if Array.length Sys.argv < 2 then invalid_arg "donner une somme puis les pièces";
    let somme = int_of_string Sys.argv.(1) in
    let args = Array.to_list (Array.sub Sys.argv 2 (Array.length Sys.argv - 2)) in
    let pieces = List.map int_of_string args in
    match minimum_pieces somme pieces with
    | None -> print_endline "impossible"
    | Some nombre -> Printf.printf "minimum=%d\n" nombre
  with
  | Failure _ -> prerr_endline "Erreur : somme et pièces doivent être entières."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2
