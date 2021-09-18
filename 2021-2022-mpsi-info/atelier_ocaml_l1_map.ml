(* Appliquer une fonction à chaque entier d’une liste.
   Exemple CLI : extension 3 1 2 4
   Version base puis extension ; bibliothèque standard uniquement. *)
let rec appliquer f = function [] -> [] | x::xs -> f x :: appliquer f xs
let doubler xs = appliquer (fun x -> 2*x) xs
let affine a b xs = appliquer (fun x -> a*x+b) xs
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (print_endline (texte (doubler (entiers args))))
  | "extension" :: args -> (match args with a::b::xs -> print_endline (texte (affine (int_of_string a) (int_of_string b) (entiers xs))) | _ -> invalid_arg "donner a b puis la liste")

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2
