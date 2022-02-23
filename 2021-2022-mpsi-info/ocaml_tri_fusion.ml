(* Consigne : écrire un tri fusion fonctionnel conservant les doublons.
   Exemple : ./exercise 5 -1 3 3 affiche "-1 3 3 5".
   cmp a b <= 0 signifie a avant b. Les égalités sont prises à gauche.
   Coût O(n log n), mémoire auxiliaire O(n). *)
let rec prendre n liste =
  if n = 0 then ([],liste)
  else match liste with
    | [] -> ([],[])
    | tete :: suite ->
        let prefixe,reste = prendre (n-1) suite in
        (tete :: prefixe,reste)
let rec fusionner cmp gauche droite =
  match gauche,droite with
  | [],suite | suite,[] -> suite
  | a :: suite_a,b :: suite_b ->
      if cmp a b <= 0 then a :: fusionner cmp suite_a droite
      else b :: fusionner cmp gauche suite_b
let rec trier cmp = function
  | [] -> []
  | [_] as singleton -> singleton
  | liste ->
      let gauche,droite = prendre (List.length liste / 2) liste in
      fusionner cmp (trier cmp gauche) (trier cmp droite)
let () =
  try
    let args = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    let nombres = List.map int_of_string args in
    let resultat = trier compare nombres in
    print_endline (String.concat " " (List.map string_of_int resultat))
  with Failure _ -> prerr_endline "Erreur : chaque argument doit être un entier."; exit 2
