/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   btree_apply_infix.c                                :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/16 02:24:34 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/16 12:35:07 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */


void btree_apply_infix(t_btree *root, void (*applyf)(void *))
{
    if (!root)
        return ;
    btree_apply_infix(root->left, applyf);
    applyf(root->item);
    btree_apply_infix(root->right, applyf);
}

//lecture facon livre de gauche a droite