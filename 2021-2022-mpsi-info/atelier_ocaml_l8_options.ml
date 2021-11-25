(* Retourner None pour une division non définie.
   Exemple CLI : extension 18 2
   Version base puis extension ; bibliothèque standard uniquement. *)
let diviser a b = if b=0. then None else Some(a/.b)
let afficher = function None -> print_endline "none" | Some x -> Printf.printf "%.6f\n" x
let lier option f = match option with None -> None | Some x -> f x
let racine x = if x<0. then None else Some(sqrt x)
let racine_quotient a b = lier (diviser a b) racine
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (match args with [a;b] -> afficher (diviser (float_of_string a) (float_of_string b)) | _ -> invalid_arg "deux nombres requis")
  | "extension" :: args -> (match args with [a;b] -> afficher (racine_quotient (float_of_string a) (float_of_string b)) | _ -> invalid_arg "deux nombres requis")

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2
