(* Former des couples puis calculer un produit scalaire.
   Exemple CLI : extension 1,2,3 4,5,6
   Version base puis extension ; bibliothèque standard uniquement. *)
let rec associer a b = match a,b with [],[] -> [] | x::xs,y::ys -> (x,y)::associer xs ys | _ -> invalid_arg "tailles différentes"
let produit_scalaire a b = List.fold_left (fun s (x,y) -> s+x*y) 0 (associer a b)
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (match args with [a;b] -> let p=associer (csv a) (csv b) in print_endline (String.concat " " (List.map (fun(x,y)->Printf.sprintf "(%d,%d)" x y) p)) | _ -> invalid_arg "deux listes CSV requises, - pour vide")
  | "extension" :: args -> (match args with [a;b] -> Printf.printf "%d\n" (produit_scalaire (csv a) (csv b)) | _ -> invalid_arg "deux listes CSV requises")

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2
