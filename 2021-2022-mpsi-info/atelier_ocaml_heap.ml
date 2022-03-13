(* Rechercher un minimum puis trier avec un tas binaire.
   Exemple CLI : extension 4 -2 3 3
   Version base puis extension ; bibliothèque standard uniquement. *)
let minimum = function [] -> None | x::xs -> Some(List.fold_left min x xs)
let tri_tas xs =
 let a=Array.of_list xs in let n=Array.length a in
 let echanger i j=let x=a.(i) in a.(i)<-a.(j); a.(j)<-x in
 let rec descendre taille i=let g=2*i+1 in if g<taille then (let d=g+1 in let m=if d<taille && a.(d)<a.(g) then d else g in if a.(m)<a.(i) then (echanger i m;descendre taille m)) in
 for i=n/2-1 downto 0 do descendre n i done;
 let resultat=ref [] in
 for taille=n downto 1 do resultat:=a.(0)::!resultat; echanger 0 (taille-1); descendre (taille-1) 0 done;
 List.rev !resultat
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (match minimum (entiers args) with None -> print_endline "vide" | Some x -> Printf.printf "%d\n" x)
  | "extension" :: args -> (print_endline (texte (tri_tas (entiers args))))

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2
