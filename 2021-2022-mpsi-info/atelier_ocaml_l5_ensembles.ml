(* Normaliser une liste puis calculer une intersection.
   Exemple CLI : extension 1,2,2,3 2,3,4
   Version base puis extension ; bibliothèque standard uniquement. *)
let normaliser xs = List.sort_uniq compare xs
let intersection xs ys =
 let rec fusion a b = match a,b with [],_ | _,[] -> [] | x::xs,y::ys -> if x=y then x::fusion xs ys else if x<y then fusion xs b else fusion a ys in
 fusion (normaliser xs) (normaliser ys)
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (print_endline (texte (normaliser (entiers args))))
  | "extension" :: args -> (match args with [a;b] -> print_endline (texte (intersection (csv a) (csv b))) | _ -> invalid_arg "deux listes CSV requises")

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2
