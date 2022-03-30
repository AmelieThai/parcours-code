(* Insérer des priorités dans une liste ordonnée.
   Exemple CLI : extension 3,1 4,2,2
   Version base puis extension ; bibliothèque standard uniquement. *)
let rec inserer x = function [] -> [x] | y::ys as file -> if x<=y then x::file else y::inserer x ys
let creer xs=List.fold_left (fun f x->inserer x f) [] xs
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (print_endline (texte (creer (entiers args))))

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2
