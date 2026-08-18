/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   btree_apply_prefix.c                               :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/16 02:08:29 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/16 12:35:25 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

void print_item(void *item)
{
    int value = *(int *)item;
    char c = value + '0';
    write(1, &c, 1);
}

void btree_apply_prefix(t_btree *root, void (*applyf)(void *))
{
    if (!root)
        return ;
    applyf(root->item);
    btree_apply_prefix(root->left, applyf);
    btree_apply_prefix(root->right, applyf);
}

//lecture de bas en haut progressivement
