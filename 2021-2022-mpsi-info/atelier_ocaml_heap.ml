(* Rechercher un minimum puis trier avec un tas binaire.
   Exemple CLI : extension 4 -2 3 3
   Version base puis extension ; bibliothèque standard uniquement. *)
let minimum = function [] -> None | x::xs -> Some(List.fold_left min x xs)
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (match minimum (entiers args) with None -> print_endline "vide" | Some x -> Printf.printf "%d\n" x)

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2
