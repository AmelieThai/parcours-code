(* Enfiler des valeurs puis servir le premier élément.
   Exemple CLI : extension 1 2 3
   Version base puis extension ; bibliothèque standard uniquement. *)
let enfiler x file = file@[x]
let servir = function [] -> None | x::xs -> Some(x,xs)
let creer xs = List.fold_left (fun f x -> enfiler x f) [] xs
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (match servir (creer (entiers args)) with None -> print_endline "vide" | Some(x,xs) -> Printf.printf "premier=%d reste=%s\n" x (texte xs))

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2
