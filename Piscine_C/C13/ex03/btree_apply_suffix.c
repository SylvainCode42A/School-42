/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   btree_apply_suffix.c                               :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/16 12:38:56 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/16 12:40:16 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

void btree_apply_suffix(t_btree *root, void (*applyf)(void *))
{
    if (!root)
        return ;
    btree_apply_suffix(root->left, applyf);
    btree_apply_suffix(root->right, applyf);
    applyf(root->item);
}